"""Cycle mean radius on complete co-observation windows.
Each time a scalar field exists up to tolerance r iff every cycle
has absolute sum <= r times its length. Compute over all simple cycles."""
from compare_io import *
from route import core,patterns
from scipy.optimize import linprog
def routes(nodes):
    for k in range(3,len(nodes)+1):
        for sub in itertools.combinations(nodes,k):
            for p in itertools.permutations(sub[1:]):
                if p[0]<p[-1]:yield (sub[0],*p)
def matrix(nodes,keys):
    C=[]
    names=[]
    for cycle in routes(nodes):
        v=np.zeros(len(keys))
        for i,j in zip(cycle,cycle[1:]+cycle[:1]):
            if (i,j)in keys:v[keys.index((i,j))]=1
            else:v[keys.index((j,i))]=-1
        names.append('-'.join(cycle))
        C.append(v/len(cycle))
    return np.array(C),names
def graph_stats(year,g,skip=None):
    nodes=sorted(set(itertools.chain(*g)));keys=list(g)
    t0,state=patterns(g)
    t=np.flatnonzero(state==2**len(g)-1)+t0
    y=np.column_stack([e.y[np.searchsorted(e.t,t)]for e in g.values()])
    async_avg=np.array([e.y.mean()for e in g.values()])
    if skip:
        k=keys.index(skip)
        keys=keys[:k]+keys[k+1:]
        y=np.delete(y,k,axis=1);async_avg=np.delete(async_avg,k)
    def incidence(key):
        return np.eye(len(nodes))[nodes.index(key[0])]-np.eye(len(nodes))[nodes.index(key[1])]
    M=np.stack([incidence(k)for k in keys])[:,:-1]
    # enumerate simple loops excluding a deleted edge
    C,names=matrix(nodes,list(g))
    if skip:
        keep=C[:,k]==0
        C=np.delete(C[keep],k,axis=1)
        names=[n for n,b in zip(names,keep)if b]
    check(np.max(abs(C@M))<1e-14,'cycle basis')
    def radius(obs):
        score=np.abs(C@obs)
        sol=linprog(np.eye(M.shape[1]+1)[-1],A_ub=np.column_stack([np.vstack([M,-M]),-np.ones(2*len(M))]),
                 b_ub=np.r_[obs,-obs],bounds=(None,None),method='highs',options={'primal_feasibility_tolerance':1e-9})
        check(sol.success and abs(sol.fun-score.max())<1e-7,'LP radius')
        return score.max(),names[score.argmax()]
    r0,loop=radius(async_avg);r1,hit=radius(y.mean(axis=0))
    r=np.empty(len(t))
    for start in range(0,len(t),2500):
        vals=y[start:start+2500]@C.T
        r[start:start+len(vals)]=abs(vals).max(axis=1)
    check(r1<=r.mean()+1e-8,'convexity')
    for ix in np.unique(np.r_[np.linspace(0,len(t)-1,23,dtype=int),np.argmax(r),np.argmin(r)]):
        check(abs(radius(y[ix])[0]-r[ix])<1e-7,'slice')
    label='-'.join(skip)if skip else ''
    tag=dict(year=year,removed=label,n=len(t),edges=len(keys),loops=len(names))
    summary=dict(**tag,async_radius=r0,async_cycle=loop,matched_average_radius=r1,matched_cycle=hit,
       avg_of_each=r.mean(),median=np.median(r),q95=np.quantile(r,.95),peak=r.max(),min=r.min())
    days=[]
    for d in np.unique(t//86400):
        mask=t//86400==d
        x,idx=radius(y[mask].mean(axis=0))
        days.append(dict(**tag,day_mjd=d,duration=mask.sum(),daily_radius=x,daily_cycle=idx,
                  avg_of_each=r[mask].mean(),peak=r[mask].max()))
    return summary,days
def main(loader=getnet):
    results=[];byday=[]
    for year in FILES:
        g=core(year,loader(year))
        for skip in [None,('IT','FS') if year==2022 else ('UY','US')]:
            s,d=graph_stats(year,g,skip)
            results.append(s);byday.extend(d)
            print(year,s['removed'],'n',s['n'],'loops',s['loops'],'radius',*(round(s[f],9)for f in ('async_radius','matched_average_radius','avg_of_each','peak')))
    store('whole',results);store('whole_days',byday)
if __name__=='__main__':main()
