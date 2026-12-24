"""Observable coverage with/without all edges. Same-window deletion checks.
No missing reference labels imputed. Aggregate ratios are often algebraically related."""
from compare_io import *
from windows import cross
def paths(g,k):
    b,a=k
    for j in sorted({v for e in g for v in e}-{a,b}):
        if not all((u,v)in g or (v,u)in g for u,v in [(b,j),(j,a)]):continue
        yield j,[directed(g,b,j),directed(g,j,a)]
def metrics(y):
    if not len(y):return dict(n=0)
    return dict(n=len(y),mean=y.mean(),mae=abs(y).mean(),rms=np.sqrt((y*y).mean()),peak=abs(y).max())
def multi(year,g):
    rows=[];pred=[];unlab=[]
    for key,e in g.items():
        indirect=[]
        for j,edges in paths(g,key):
            t,m,v=cross(edges)
            if len(t):indirect.append((j,t,v))
        tag=dict(year=year,edge=e.key,valid=len(e.y),routes=len(indirect))
        if not indirect:
            rows.append(dict(**tag,through=0,no_direct=0,shared=0));continue
        union=np.unique(np.concatenate([t for j,t,v in indirect]))
        values=np.full((len(indirect),len(union)),np.nan)
        for r,(j,t,v)in enumerate(indirect):values[r,np.searchsorted(union,t)]=v
        n=np.isfinite(values).sum(0)
        approx=np.nanmean(values,axis=0)
        gap=np.nanmax(values,axis=0)-np.nanmin(values,axis=0)
        check(np.all(n>0),'indirect routes')
        mask=np.isin(union,e.t,assume_unique=True)
        t=union[mask]
        direct=np.searchsorted(e.t,t)
        r=approx[mask]-e.y[direct]
        med=t.min()+(t.max()-t.min())/2
        first=t<=med
        last=~first
        pred.append(dict(**tag,test='all',**metrics(r)))
        pred.append(dict(**tag,test='late',**metrics(r[last])))
        pred.append(dict(**tag,test='late_bias_adjusted',**metrics(r[last]-r[first].mean())))
        past=direct-np.ones_like(direct)
        ok=(past>=0)&(e.t[past]==t-1)
        pred.append(dict(**tag,test='same_subset',**metrics(r[ok])))
        pred.append(dict(**tag,test='last_second',**metrics(e.y[past[ok]]-e.y[direct[ok]])))
        for j in range(1,len(indirect)+1):
            p=(~mask)&(n==j)
            if np.any(p):
                unlab.append(dict(**tag,available_routes=j,n=p.sum(),mean=approx[p].mean(),
                     peak_abs=abs(approx[p]).max(),spread_mean=gap[p].mean()if j>1 else None,
                     spread_peak=gap[p].max()if j>1 else None))
        rows.append(dict(**tag,through=len(union),no_direct=sum(~mask),shared=len(t),
                       additional_percent=100*sum(~mask)/len(e.y),n_indirect2=sum((~mask)&(n>=2)),
                       shared_error=r.mean(),shared_rms=np.sqrt((r*r).mean()),shared_peak=abs(r).max()))
    return rows,pred,unlab

def core(year,g):
    return {k:v for k,v in g.items() if 'DE'not in k and not(year==2022 and 'US'in k)}
def patterns(g):
    t0=min(e.t.min()for e in g.values());tn=max(e.t.max()for e in g.values())
    state=np.zeros(tn-t0+1,dtype=np.uint32)
    for j,e in enumerate(g.values()):state[e.t-t0]|=1<<j
    return t0,state
def components(nodes,es):
    parts=[]
    for v in nodes:
        if any(v in p for p in parts):continue
        p={v}
        for _ in range(len(nodes)):
            for e in es:
                if p.intersection(e):p.update(e)
        parts.append(p)
    return parts

def counts(year,g):
    labels=list(g);n=len(labels);nodes=sorted(set(itertools.chain(*labels)))
    t0,state=patterns(g)
    hist=np.bincount(state)
    seen={k:0 for k in labels};info=[];full=0
    for i in np.flatnonzero(hist):
        edge=[k for j,k in enumerate(g)if i>>j&1]
        parts=components(nodes,edge)
        if len(parts)==1:full+=hist[i]
        for k in seen:
            if any(set(k)<=p for p in parts):seen[k]+=hist[i]
        info.append(dict(year=year,seconds=hist[i],n_valid_edges=len(edge),n_components=len(parts),
               sets='|'.join(','.join(sorted(p))for p in parts),edges=' '.join(g[k].key for k in edge)))
    print('core',year,n,'all measured',hist[2**n-1],'connected',full)
    return info,seen

def main(loader=getnet):
    total=[];pred=[];unlab=[];info=[]
    for year in FILES:
        g=loader(year)
        a,b,c=multi(year,g)
        d,seen=counts(year,core(year,g))
        for r in a:
            k=tuple(r['edge'].split('-'))
            if k in seen:
                r['available_connected']=seen[k]
                r['further_via_longer_paths']=seen[k]-r['valid']-r['no_direct']
                check(r['further_via_longer_paths']>=0,'coverage')
            if r['no_direct']:print(year,r['edge'],r['no_direct'],r['n_indirect2'])
        total+=a;pred+=b;unlab+=c;info+=d
    store('route_coverage',total);store('prediction',pred)
    store('unlabelled',unlab);store('patterns',info)
if __name__=='__main__':main()
