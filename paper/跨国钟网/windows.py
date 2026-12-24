"""Compare common-grid, matched-day, and asynchronous ratios on all triangles.
Durations are numbers of valid one-second intervals. No independence assumption."""
from compare_io import *
def cross(es):
    t=es[0][1].t
    for sg,e in es[1:]:t=np.intersect1d(t,e.t,assume_unique=True)
    v=np.array([sg*e.y[np.searchsorted(e.t,t)]for sg,e in es])
    return t,v,v.sum(0)
def daily(t,v):
    d,i,n=np.unique(t//86400,return_index=True,return_counts=True)
    return {k:a/c for k,a,c in zip(d,np.add.reduceat(v,i),n)}
def w1(ta,tb):
    # Uniform on two lists of observed seconds (no repeats within either).
    lo=min(ta.min(),tb.min());a=ta-lo;b=tb-lo
    t=np.union1d(a,b)
    l=np.searchsorted(a,t,'right')/len(a)
    r=np.searchsorted(b,t,'right')/len(b)
    return np.sum(abs(l[:-1]-r[:-1])*np.diff(t))
def areas(es,t,v):
    y=np.array([s*e.y.mean()for s,e in es])
    avg=v.mean(axis=1)
    d=[daily(e.t,s*e.y)for s,e in es]
    dm=set(d[0]).intersection(*d[1:])
    same_day=np.mean([sum(w[k]for w in d)for k in sorted(dm)])
    other=[];effect=[]
    for (s,e),a in zip(es,avg):
        if len(e.y)==len(t):other.append(a)
        else:other.append(s*e.y[~np.isin(e.t,t,assume_unique=True)].mean())
        effect.append((other[-1]-a)*(1-len(t)/len(e.t)))
    check(abs(y.sum()-sum(effect)-avg.sum())<1.e-8,'decomposition')
    return y.sum(),same_day,len(dm),sum(effect),effect

def run(year,g):
    data=[];detail=[];days=[];quant=[];split=[]
    worst={}
    for tri,es in triangles(g):
        tag='-'.join(tri);p=dict(year=year,cycle=tag)
        t,v,x=cross(es)
        if not len(t):
            data.append(dict(**p,n=0));continue
        raw,day,nday,gap,de=areas(es,t,v)
        # A node's two incident edges carry opposite signs on this cycle.
        transport=[w1(es[i][1].t,es[i-1][1].t)for i in range(3)]
        check(abs(x.mean()+gap-raw)<1e-8,'signed shift')
        row=dict(**p,n=len(t),common_days=len(np.unique(t//86400)),matched_days=nday,async_mean=raw,
            matched_day=day,sync_mean=x.mean(),signed_window_effect=gap,abs_mean_gain=abs(raw)-abs(x.mean()),
            mean_abs_sync=abs(x).mean(),sd_sync=x.std(ddof=0),peak_abs_sync=abs(x).max(),
            rms_sync=np.sqrt(np.mean(x*x)),W1_sum_seconds=sum(transport),
            ratio=abs(x.mean()/raw)if raw!=0 else None)
        data.append(row)
        for i,(s,e)in enumerate(es):
            detail.append(dict(**p,link=e.key,sign=s,first_node=tri[i],valid=len(e.t),intersection=len(t),
                W1_seconds=transport[i],signed_effect=de[i]))
        l=t//86400
        for d in np.unique(l):
            ix=(l==d)
            days.append(dict(**p,mjd=d,n=ix.sum(),mean=x[ix].mean(),rms=np.sqrt(np.mean(x[ix]**2)),
                maxabs=abs(x[ix]).max(),max_to_integer=abs(x[ix]-np.rint(x[ix])).max()))
        group=np.rint(x)
        quant.append(dict(**p,max_distance=abs(x-group).max(),min_round=group.min(),max_round=group.max(),
            n_within_002=(abs(x-group)<.002).sum(),n=len(x),**{'at_%d'%k:(group==k).sum()for k in range(-9,2)}))
        for tag2,b in [('odd',(t%2==1)),('even',(t%2==0)),('first',t<((t.min()+t.max())/2)),
                       ('last',t>=((t.min()+t.max())/2))]:
            if b.any():split.append(dict(**p,slice=tag2,n=b.sum(),mean=x[b].mean(),sd=x[b].std(),max_abs=abs(x[b]).max()))
        worst[tag]=([e.key for s,e in es],row)
    drop=[]
    for e in g.values():
        q=[r for edges,r in worst.values()if e.key not in edges]
        if q:drop.append(dict(year=year,excluded=e.key,surviving_cycles=len(q),
                           peak_after=max(a['peak_abs_sync']for a in q),
                           max_abs_mean_after=max(abs(a['sync_mean'])for a in q)))
    print(year,'triangles',len(data),'smaller',sum(a['abs_mean_gain']>0 for a in data))
    print('median |cycle| by mode',[np.median([abs(a[k])for a in data])for k in ('async_mean','matched_day','sync_mean')])
    return dict(triangles=data,by_edge=detail,by_day=days,integer_grids=quant,time_split=split,drop_edge=drop)
def main(loader=getnet):
    allrows={}
    for year in FILES:
        for name,tbl in run(year,loader(year)).items():allrows.setdefault(name,[]).extend(tbl)
    for name,tbl in allrows.items():store(name,tbl)
if __name__=='__main__':main()
