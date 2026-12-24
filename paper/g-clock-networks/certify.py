"""Rational lower/upper certificates for the averaged clock inverse problem.
Optimisation may be inexact. Only the chosen signs/projection directions are
used, with residuals repaired over rationals. Input is the published table, not
uncertain physical truth. Scale is 1e-18, slope per 86400 seconds.
"""
from compare_io import *
from drift import cases,cycles
from fractions import Fraction as Q
from math import lcm
import json

def dot(a,b):
    return sum(Q(x)*y for x,y in zip(a,b))
def mv(M,x):
    return [sum(int(c)*a for c,a in zip(row,x))for row in M]
def solve(A,b):
    n=len(b)
    w=[[Q(a) for a in row]+[v] for row,v in zip(A,b)]
    for k in range(n):
        z=next(j for j in range(k,n)if w[j][k])
        w[k],w[z]=w[z],w[k]
        d=w[k][k];w[k]=[a/d for a in w[k]]
        for j in range(n):
            if j==k:continue
            c=w[j][k]
            w[j]=[u-c*v for u,v in zip(w[j],w[k])]
    return [r[-1]for r in w]
def literal_means(year,g):
    with (OUT/'edge_check.tsv').open()as f:
        rows={r['edge']:r for r in csv.DictReader(f,delimiter='\t') if int(r['year'])==year}
    y=[]
    for e in g.values():
        v=rows[e.key];dd=e.meta
        check(int(v['n'])==len(e.y),'raw count')
        m=Q(int(v['integer_sum_1e50']),int(v['n'])*10**32)
        c=Q(dd['numrhoBA'])*Q(dd['nu0A'])/(Q(dd['denrhoBA'])*Q(dd['nu0B']))-1
        y.append(c*10**18+m*Q(dd['sB'])/Q(dd['nu0B']))
        check(abs(float(y[-1])-e.y.mean())<1.e-7,'mean mismatch')
    return y
def segments(g,nodes,B,H):
    """Integer prefix counts on runs between changes in sample availability."""
    stats=[]
    for j,v in enumerate(nodes):
        ix=np.flatnonzero(B[:,j])
        T=[list(g.values())[k].t for k in ix]
        t0=min(t.min()for t in T);tn=max(t.max()for t in T)
        changes=np.zeros(tn-t0+1,bool);changes[[0,-1]]=True
        for t in T:
            ii=np.flatnonzero(np.diff(t)!=1)
            points=np.r_[t[0],t[ii+1],t[ii]+1,t[-1]+1]-t0
            changes[points[points<len(changes)]]=True
        cuts=t0+np.flatnonzero(changes)
        first,last=cuts[:-1],cuts[1:]-1
        counts=[len(t)for t in T]
        a=np.stack([np.searchsorted(t,first,'right')for t in T],axis=1)
        d=np.stack([np.searchsorted(t,last,'right')for t in T],axis=1)
        n=last-first+1
        check(np.all((d==a)|(d-a==n[:,None]-1)),'piecewise linear')
        check(int(n.sum())*max(counts)*4<2**63,'int64 guard')
        # On every interval the edge CDFs are arithmetic progressions.
        K=B[ix,j]
        Z=H[:,ix].T*K[:,None]
        f=(a/counts)@Z;q=(d/counts)@Z
        stats.append((ix,K,counts,a,d,n,f,q))
    return stats

def support_exact(stats,coef):
    """Exact sum of absolute projected vectors, without sign choices in floats."""
    total=Q()
    for ix,K,counts,a,d,n,_,_ in stats:
        mult=lcm(*counts)
        alpha=[int(k)*int(coef[i])*(mult//c) for i,k,c in zip(ix,K,counts)]
        left=a.astype(object)@np.array(alpha,dtype=object)
        right=d.astype(object)@np.array(alpha,dtype=object)
        num=0
        for s,t,r in zip(left,right,n.tolist()):
            if s>t:s,t=t,s
            if s>=0 or t<=0:
                num+=abs((s+t)*r)//2
            else:
                step=(t-s)//(r-1)
                k=(-s+step-1)//step
                num+=(s+t)*r//2-2*k*s-k*(k-1)*step
        total+=Q(num,mult*86400)
    return total

def exact_atoms(stats,directions,m):
    """Use arbitrary one-switch sign patterns on each interval.
    Floating point is used only to choose the pattern. Every selected
    pattern always gives a feasible history. All resulting costs are exact."""
    M=[[Q() for _ in range(m)]for _ in directions]
    digests=[]
    for j,p in enumerate(directions):
        digest=sha256()
        for ix,K,counts,a,d,n,f,g in stats:
            s=f@p;z=g@p
            fwd=s<=z
            lo=np.minimum(s,z);h=abs(z-s)
            k=np.where(lo>=0,0.,np.where(np.maximum(s,z)<0,n,np.ceil(
                np.divide(-lo*(n-1),h,out=np.zeros_like(h),where=h>0))))
            k=np.clip(k,0,n).astype(np.int64)
            # count k negative signs at low-projection end; tie rule arbitrary
            digest.update(np.where(fwd,k,-k).astype('<i8').tobytes())
            u=n-2*k
            w=n*(n-1)//2-k*(k-1)
            for l,e in enumerate(ix):
                val=u*np.where(fwd,a[:,l],d[:,l])
                val+=np.where(a[:,l]==d[:,l],0,np.where(fwd,w,-w))
                M[j][e]+=Q(int(val.sum())*int(K[l]),86400*counts[l])
        digests.append(digest.hexdigest())
    return M,digests

def pair_weights(stats,C):
    """Sum W1 over the two incident measures at each vertex of a simple loop.
    Exact integer integration of |linear CDF difference| on each run."""
    weights=[Q()for _ in C]
    for ix,K,counts,a,d,n,_,_ in stats:
        coeff={}
        # Products n*N_i*N_j could overflow int64; use Python integers for sums.
        for i,j in itertools.combinations(range(len(ix)),2):
            u,v=counts[i],counts[j]
            check(2*u*v<2**63,'pair product')
            left=a[:,i]*v-a[:,j]*u
            right=d[:,i]*v-d[:,j]*u
            part=0
            for s,t,r in zip(left.tolist(),right.tolist(),n.tolist()):
                if s>t:s,t=t,s
                part+=abs((s+t)*r)//2 if s>=0 or t<=0 else 0
                if s<0<t:
                    step=(t-s)//(r-1)
                    h=(-s+step-1)//step
                    part+=(s+t)*r//2-h*(2*s+(h-1)*step)
            coeff[i,j]=Q(part,86400*u*v)
        for j,c in enumerate(C):
            pair=tuple(np.flatnonzero(c[ix]))
            if len(pair):weights[j]+=coeff[pair]
    return weights

def envelope(q,digits=6,up=False):
    u=q*10**digits
    number=-((-u.numerator)//u.denominator)if up else u.numerator//u.denominator
    return str(D(number).scaleb(-digits))
def validate(v,y,stat,H,B,C,dist,labels):
    r,m=H.shape
    check(v['basis']==H.tolist(),'same basis')
    delta=Q(str(v['delta']))
    single=max((max(0,abs(t)-delta*int(abs(k).sum()))/w,tag)for t,k,w,tag in zip(mv(C,y),C,dist,labels))
    p=np.rint(np.array(v['score'])*10**11).astype(np.int64)
    s=mv(H.T,p.tolist())
    den=support_exact(stat,s)
    lo=(abs(dot(s,y))-delta*sum(map(abs,s)))/den
    error=[min(delta,max(-delta,Q(str(x))))for x in v['noise']]
    q=np.array(v['atoms']+np.eye(r).tolist(),float)
    M,digest=exact_atoms(stat,q,m)
    a=[Q(str(x))for x in v['weights']]
    y0=[t-e-dot(a,col[:len(a)])for t,e,col in zip(y,error,zip(*M))]
    # Solve H * (y0 - basis correction) = 0 exactly
    basis=[mv(H,col)for col in M[-r:]]
    a.extend(solve(list(zip(*basis)),mv(H,y0)))
    offsets=[t-e-dot(a,col)for t,e,col in zip(y,error,zip(*M))]
    check(not any(mv(H,offsets)),'exact equality')
    check(len(a)==len(M),'length')
    hi=sum(map(abs,a))
    check(single[0]<=hi and lo<=hi,'certificate')
    header=dict(year=v['year'],subset=v['subset'],delta=v['delta'])
    res=dict(**header,single_low=envelope(single[0]),single_high=envelope(single[0],up=True),
            cycle=single[1],joint_low=envelope(lo),joint_high=envelope(hi,up=True),
            spread=float(hi-lo),strictly_more=int(lo>single[0]))
    payload=dict(**header,score=s,den=str(den),low=str(lo),high=str(hi),single=str(single[0]),
        noise=list(map(str,error)),edges=v['edges'],weights=list(map(str,a)),
        sign_hashes=digest,vertices=[list(map(str,col))for col in M],offsets=list(map(str,offsets)))
    return res,payload
def main(loader=getnet,only=None):
    data=json.loads((OUT/'directions.json').read_text())
    out=[];exact=[]
    for year in FILES:
        graph=loader(year)
        for space,g in cases(year,graph).items():
            todo=[v for v in data if v['year']==year and v['subset']==space and (only is None or only(v))]
            if not todo:continue
            nodes,B,H,C,labels=cycles(g)
            y=literal_means(year,g)
            stat=segments(g,nodes,B,H);dist=pair_weights(stat,C)
            for v in todo:
                check(v['edges']==[e.key for e in g.values()],'edge order')
                res,pay=validate(v,y,stat,H,B,C,dist,labels)
                print(year,space,v['delta'],res['joint_low'],res['joint_high'],res['spread'],flush=True)
                out.append(res);exact.append(pay)
            del stat
    if only is None:
        store('certified',out)
        (OUT/'rational_proof.json').write_text(json.dumps(exact,indent=1)+'\n')
if __name__=='__main__':main()
