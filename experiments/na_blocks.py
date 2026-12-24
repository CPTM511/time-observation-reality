"""Block-level checks of predictive score, not confirmatory p values."""
from na_fit import *
def regroup(m,groups):
    out={k:np.zeros(len(n)) for k in m}
    details=[]
    for g in np.unique(groups):
        tr=index[groups!=g]
        te=index[groups==g]
        for k,v in m.items():
            out[k][te]=evalv(v,fit(v,tr),te)
        diff=(out['quantum']-out['classical'])[te]
        details.append(dict(group=g,scans=te+1,range=[powers[te,1].min(),powers[te,1].max()],delta=diff.sum()))
    a=out['quantum']-out['classical']
    return dict(total={k:v.sum() for k,v in out.items()},diff=summary_scores(a),groups=details)
def resample(size,rng,B=2400):
    starts=rng.integers(len(n),size=(B,int(np.ceil(len(n)/size))))
    seq=((starts[:,:,None]+np.arange(size))%len(n)).reshape(B,-1)[:,:len(n)]
    return np.stack([np.bincount(z,minlength=len(n)) for z in seq])
def stat(values):
    values=np.array(values)
    return dict(mean=values.mean(),median=np.median(values),sd=values.std(ddof=1),quantiles=np.quantile(values,[.025,.05,.25,.75,.95,.975]),nonpositive=int(np.sum(values<=0)))
def block(m,weights):
    Q,C=m['quantum'],m['classical']
    qf=fit(Q,odd);cf=fit(C,odd)
    d=evalv(Q,qf,even)-evalv(C,cf,even)
    df=d/n[even]*1e6
    per=[];eq=[];sc=[];agg=[]
    for w in weights:
        q=fit(Q,odd,w[odd])
        c=fit(C,odd,w[odd])
        e=evalv(Q,q,even)-evalv(C,c,even)
        per.append((w[even]@e)/(w[even]@n[even])*1e6)
        eq.append((w[even]@(e/n[even]))/w[even].sum()*1e6)
        agg.append(w[even]@e)
        sc.append(norm(q))
    return dict(refit_total=stat(agg),refit_rate=stat(per),refit_equal=stat(eq),fixed_total=stat(weights[:,even]@d),fixed_equal=stat((weights[:,even]@df)/weights[:,even].sum(axis=1)),qscale=stat(sc))
def garble(m):
    q=m['quantum']
    c=m['classical']
    # per-scan training, cross-fit held-out positions within scan, same penalty and flexibility
    # independent of this, split all complete power triplets into odd/even and use per-triplet fit
    out={}
    for flag in ('triplet','scan'):
        groups=idx if flag=='triplet' else index
        arr=[]
        for k in np.unique(groups):
            ii=index[groups==k]
            row=dict(group=k,scans=ii+1,power=powers[ii[0],1])
            for tag,v in [('q',q),('c',c),('any',np.ones_like(q))]:
                g=fit(v,ii)
                row[tag]=dict(train=evalv(v,g,ii).sum(),gain=norm(g))
                if flag=='triplet':
                    tr=np.intersect1d(odd,ii)
                    te=np.intersect1d(even,ii)
                    if len(tr)*len(te): row[tag]['test']=evalv(v,fit(v,tr),te).sum()
                else:
                    # conditional on subtotal of each subset, fitting and scoring exactly separately
                    hh=0.
                    for s0 in (0,1):
                        tr=np.arange(s0,41,2)
                        te=np.arange(1-s0,41,2)
                        p=solve(getx(v,ii)[:,tr],y[ii][:,tr])
                        u=1+getx(v,ii)[:,te]@p
                        hh+=float((y[ii][:,te]*np.log(expected(u))).sum())
                    row[tag]['test_both']=hh
            arr.append(row)
        def pivot(f):
            sub=[a for a in arr if f in a['any']]
            return dict(cells=len(sub),count=sum(len(a['scans']) for a in sub),**{k:sum(a[k][f] for a in sub) for k in ['q','c','any']},win=sum(a['q'][f]>a['c'][f]+1e-9 for a in sub),lose=sum(a['q'][f]<a['c'][f]-1e-9 for a in sub))
        out[flag]=dict(train=pivot("train"),test=pivot("test" if flag=="triplet" else "test_both"),rows=arr)
    return out
if __name__=='__main__':
    seed=231222
    rng=np.random.default_rng(seed)
    B=2400
    weights={i:resample(i,rng,B) for i in [3,6,12,24]}
    result=dict(seed=seed,B=B)
    for key,settings in [('script',{}),('text',BRANCH)]:
        m=models(**settings)
        groups={f'{g}mW':np.floor(powers[:,1]/g).astype(int) for g in [5,10]}
        groups.update(consecutive=index//8,power=idx)
        result[key]=dict(regroup={tag:regroup(m,a) for tag,a in groups.items()},block={k:block(m,a) for k,a in weights.items()},allow=garble(m))
    emit(result)
