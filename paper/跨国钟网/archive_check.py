"""Comparison with Table II of Pizzocaro et al., PRResearch 8, 033250.
Each data series kept complete for the primary report.
Only sensitivity analyses use numerical or temporal trimming.
All reported offsets here, even large ones, use units 1e-18."""
from compare_io import *

# Ratio strings as printed. Last place used to test rounding consistency.
R2023={'FH-UY':'1.75757282146831299','FH-DY':'1.757572821468313043','FH-IT':'2.17747319413456473',
       'FH-US':'2.62931420989890908','DE-DY':'1.072007373634205480','UY-DY':'0.9999999999999999929',
       'UY-IT':'1.238909231832259570','UY-US':'1.495991618544900563','DY-IT':'1.238909231832259569',
       'DY-US':'1.495991618544900560','IT-US':'1.207507039343337718'}
def compare(g):
    rows=[]
    for key,target in R2023.items():
        e=g[tuple(key.split('-'))];d=e.meta
        ref=D(d['nu0B'])/D(d['nu0A'])
        scale=D('1e18')
        corr=(D(d.get('grsB',0))-D(d.get('grsA',0)))*scale
        result=(D(str(e.y.mean()))+corr)
        pub=(D(target)/ref-1)*scale
        half=D('0.5')*D(10)**D(target).as_tuple().exponent/ref*scale
        approx=ref*(1+result/scale)
        rows.append(dict(pair=key,duration_h=len(e.t)/3600,ref=ref,source=target,published=float(pub),
                         mean_normalized=e.y.mean(),grs=float(corr),result=float(result),difference=float(result-pub),
                         half_ulp=float(half),match=int(abs(result-pub)<=half),rounded=str(approx.quantize(D(target)))))
    store('tableII',rows)
    print('Printed matches',sum(r['match']for r in rows),[r['pair']for r in rows if not r['match']])
def distance(t):
    ix=np.arange(len(t))
    gap=np.diff(t)!=1
    a=ix-np.maximum.accumulate(np.where(np.r_[True,gap],ix,-1))
    b=np.minimum.accumulate(np.where(np.r_[gap,True],ix,len(ix))[::-1])[::-1]-ix
    return a,b,np.minimum(a,b)
def leaves(year,e):
    x=e.y;t=e.t;a,b,m=distance(t)
    n=len(t);z=abs(x);mjd=t//86400
    tag=dict(year=year,edge=e.key)
    ci=[];trim=[];peaks=[];days=[];large=z>3e4
    for c in (1e4,2e4,3e4,5e4,1e5,1e6,1e7,1e8,1e9,1e10):
        q=z>c
        ci.append(dict(**tag,threshold=c,exceed=q.sum(),first50=((a<50)&q).sum(),last50=((b<50)&q).sum(),
            near50=((m<50)&q).sum(),max_depth=m[q].max()if q.any()else None,
            retained=n-q.sum(),mean_retained=x[~q].mean(),sd=x[~q].std()))
    for r in (0,1,5,10,20,30,40,45,49,50,51,60,90,120,300):
        k=m>=r
        trim.append(dict(**tag,trim_seconds=r,keep=k.sum(),discard_percent=100*(1-k.mean()),n_large=large[k].sum(),
            mean=x[k].mean(),sd=x[k].std(),peak=z[k].max(),median=np.median(x[k])))
    # Log all values beyond the tabulated threshold. Different segment
    # durations mean seconds are strongly dependent; no binomial significance.
    for i in np.flatnonzero(large):
        peaks.append(dict(**tag,mjd=int(mjd[i]),sod=int(t[i]%86400),y=x[i],since=a[i],until=b[i],depth=m[i]))
    for day in np.unique(mjd):
        q=mjd==day
        days.append(dict(**tag,mjd=day,valid=int(q.sum()),extreme=int(sum(large[q])),mean=x[q].mean(),
            median=np.median(x[q]),omit_day=(x.sum()-x[q].sum())/(n-q.sum())))
    print(year,e.key,n,'median',np.median(x),'events',large.sum(),'near (50 s)',(m<50).sum(),
          'segments',sum(a==0),'event segments',len(np.unique(t[large]-a[large])),
          'days',len(np.unique(mjd[large])),'days after omit',min(r['omit_day']for r in days),max(r['omit_day']for r in days))
    return dict(leaf_threshold=ci,leaf_guard=trim,leaf_extreme=peaks,leaf_days=days)
def main(loader=getnet):
    data={};checks=[]
    for year in FILES:
        g=loader(year)
        if year==2023:compare(g)
        for k,v in leaves(year,g['DE','DY']).items():data.setdefault(k,[]).extend(v)
        for e in g.values():
            a,b,m=distance(e.t);z=abs(e.y)
            q=z>3.e4
            checks.append(dict(year=year,edge=e.key,valid=len(z),large=q.sum(),large_away=((m>=50)&q).sum(),
                     n_near=(m<50).sum(),segments=(a==0).sum(),max=z.max(),median=np.median(e.y)))
    store('tails',checks)
    for k,v in data.items():store(k,v)
if __name__=='__main__':main()
