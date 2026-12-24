"""Necessary AND sufficient constraints on arbitrary temporal averaging masks.
Calculate the least common Lipschitz constant of hypothetical node histories
matching the public edge means. Units: 1e-18 per day. This is an inverse
problem on averaged data only, not a measured derivative of a clock.
"""
from compare_io import *
from route import core
from whole import routes
from scipy.optimize import linprog

def cycles(g):
    keys=list(g);nodes=sorted(set(itertools.chain(*keys)))
    B=np.array([[int(u==a)-int(u==b)for u in nodes]for a,b in keys],dtype=int)
    loops=[];labels=[]
    for route in routes(nodes):
        c=np.zeros(len(keys),int)
        for a,b in zip(route,route[1:]+route[:1]):
            if (a,b)in keys:c[keys.index((a,b))]=1
            elif (b,a)in keys:c[keys.index((b,a))]=-1
            else:break
        else:loops.append(c);labels.append('-'.join(route))
    r=len(keys)-len(nodes)+1
    # Triangles about a universal node are a fundamental cycle basis here.
    root=next(u for i,u in enumerate(nodes) if np.sum(abs(B[:,i]))==len(nodes)-1)
    take=[i for i,s in enumerate(labels)if len(s.split('-'))==3 and root in s.split('-')]
    H=np.stack(loops)[take].astype(np.int64)
    check(len(H)==r and np.linalg.matrix_rank(H)==r and not np.any(H@B),'rank')
    return nodes,B,H,np.stack(loops),labels
def events(times):
    p=np.flatnonzero(np.diff(times)>1)
    return np.r_[times[0],times[p]+1,times[p+1],times[-1]+1]
def breakpoints(tt):
    # Sum F(t) over all intervals [t, t+1), with t in seconds.
    left=min(t[0]for t in tt);right=max(t[-1]for t in tt)
    points=np.unique(np.concatenate([events(t)for t in tt]+[np.array([left,right])]))
    q=points[(points>=left)&(points<=right)]
    return q[:-1],q[1:]-1
def limits(tt,start,end):
    a=np.stack([np.searchsorted(t,start,'right')/len(t)for t in tt],axis=1)
    b=np.stack([np.searchsorted(t,end,'right')/len(t)for t in tt],axis=1)
    return a,b
def construct(g):
    nodes,B,H,C,names=cycles(g);keys=list(g)
    y=np.array([e.y.mean()for e in g.values()])
    b=H@y
    R=H.shape[0]
    weights=np.zeros(len(C))
    segs=[]
    for j,u in enumerate(nodes):
        ix=np.flatnonzero(B[:,j])
        tt=[g[keys[i]].t for i in ix]
        first,last=breakpoints(tt);n=(last-first+1)
        a,d=limits(tt,first,last)
        s=H[:,ix].T*B[ix,j,None]
        # Each cycle has two incident edges at any vertex it visits.
        H0=a@s;H1=d@s
        keep=(abs(H0).max(1)>0)|(abs(H1).max(1)>0)
        segs.append((H0[keep],H1[keep],n[keep]))
        costs={}
        for v,w in itertools.combinations(range(len(ix)),2):
            val=dual_sum((a[:,v]-a[:,w])[:,None],(d[:,v]-d[:,w])[:,None],n,np.ones(1))
            costs[v,w]=val[0]
        for k,c in enumerate(C):
            pair=tuple(np.flatnonzero(c[ix]))
            if len(pair):weights[k]+=costs[pair]
    X,Y,n=(np.concatenate(x)for x in zip(*segs))
    check(len(X)==len(n)and X.shape[1]==R,'pieces')
    return X,Y,n,H,b,C,names,C@y,weights

def dual_sum(X,Y,n,p):
    # Sum sign(g_t dot p)*g_t for vectors g_t linearly interpolated between X and Y.
    # The sign flips at most once within a segment. The choice on zeros is free.
    a=X@p;z=Y@p
    L=np.minimum(a,z);D=abs(z-a)
    # integer 0 <= k < n with negative value, after ordering by projection
    neg=np.where(L>=0,0.,np.where(np.maximum(a,z)<0,n,
            np.ceil(np.divide(-L*(n-1),D,out=np.zeros_like(D),where=D!=0))))
    neg=np.clip(neg,0,n)
    w=neg*(neg-1)/np.maximum(1,n-1)
    w1=.5*n-2*neg+w
    w2=.5*n-w
    # n=1 has equal endpoints, w1+w2 correct
    return (np.where(a<=z,w1,w2)@X+np.where(a<=z,w2,w1)@Y)/86400.

def bounds(S,delta,eps=3e-7,verbose=False):
    X,Y,n,H,b,C,names,m,d=S
    r=len(b)
    lower_by_loop=np.maximum(0,abs(m)-delta*abs(C).sum(1))/d
    witness=int(lower_by_loop.argmax());lo=lower_by_loop.max()
    hi=np.inf
    p0=np.linalg.lstsq(H.T,C[witness],rcond=None)[0]*np.sign(m[witness])
    point=lambda x:dual_sum(X,Y,n,x)
    unit=np.vstack((np.eye(r),-np.eye(r)))
    dirs=list(unit)
    V=np.column_stack([point(p)for p in dirs])
    check(np.linalg.matrix_rank(V)==r,'initial vertices')
    prin=V[:,:r]
    check(np.linalg.matrix_rank(prin)==r,'positive basis')
    check(abs(p0@point(p0)-d[witness])<1.e-7,'cycle cost')
    best=p0
    it=0
    while True:
        k=V.shape[1]
        obj=np.r_[np.ones(k),np.zeros(H.shape[1])]
        ans=linprog(obj,A_eq=np.column_stack([V,H]),b_eq=b,
           bounds=[(0,None)]*k+[(-delta,delta)]*H.shape[1],method='highs',
           options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        check(ans.success,ans.message)
        p=ans.eqlin.marginals
        a=ans.x[:k].copy();e=np.clip(ans.x[k:],-delta,delta)
        # Correct solvability residuals in a known basis of actual histories.
        a[:r]+=np.linalg.solve(prin,b-V@a-H@e)
        if abs(a).sum()<hi:
            hi=abs(a).sum();cols=np.flatnonzero(a)
            sol=(np.array(dirs)[cols].copy(),a[cols].copy(),e.copy())
        u=point(p)
        h=p@u
        if h>1e-12:
            new=(p@b-delta*abs(H.T@p).sum())/h
            if new>lo:lo=new;best=p
        if verbose and (it<5 or not it%25):print(it,lo,hi,h,flush=True)
        if hi-lo<eps*max(1,hi):break
        check(h>0,'unbounded')
        if it>0 and hi-lo<2.e-6 and (it%10==0 and h-1<3.e-9):break
        dirs.append(p.copy());V=np.column_stack([V,u]);it+=1
    check(lo<=hi+1e-7,'bounds')
    return dict(delta=delta,segments=len(n),cycles=len(C),max_single=lower_by_loop.max(),cycle=names[witness],
       lower=lo,upper=hi,excess=lo-lower_by_loop.max(),factor=lo/lower_by_loop.max()if lower_by_loop.max()>0 else None,
       iterations=it),best,sol

def cases(year,graph):
    g=core(year,graph)
    bad=('UY','US')if year==2023 else ('IT','FS')
    return {'all':g,'without_DS':{k:e for k,e in g.items()if 'DS' not in k},
            'without_shared_edge':{k:e for k,e in g.items()if k!=bad}}
def main(loader=getnet):
    import json
    output=[]; proofs=[];singles=[]
    for year in FILES:
        graph=loader(year)
        for space,g in cases(year,graph).items():
            S=construct(g);X,Y,n,H,b,C,names,m,dist=S
            tag=dict(year=year,subset=space)
            for label,measure,w,e in zip(names,m,dist,C):
                singles.append(dict(**tag,cycle=label,closure=measure,n_edges=sum(abs(e)),days=w,required=abs(measure)/w))
            for delta in ([0,0.1,1,2,5,10,20]if space=='all' else [0,1]):
                if delta==0 or max(abs(m)/np.abs(C).sum(1))>delta+1e-9:
                    row,p,(u,a,e)=bounds(S,float(delta))
                    output.append(dict(**tag,**row))
                    proofs.append(dict(**tag,delta=delta,edges=[v.key for v in g.values()],basis=H.tolist(),
                         score=p.tolist(),atoms=u.tolist(),weights=a.tolist(),noise=e.tolist()))
                    print(tag,delta,*[round(row[k],7)for k in ('max_single','lower','upper')],row['iterations'],flush=True)
                else:
                    output.append(dict(**tag,delta=delta,segments=len(n),cycles=len(C),max_single=0,cycle='',
                        lower=0,upper=0,excess=0,factor=None,iterations=0))
            del X,Y,S
    store('joint_drift',output);store('separate_drift',singles)
    (OUT/'directions.json').write_text(json.dumps(proofs,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':main()
