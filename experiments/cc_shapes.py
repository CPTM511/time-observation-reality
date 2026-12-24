"""Finite-width regression kernels and quality-selection controls, DESI DR1 ages.
Treat 'dt' as the working weight denominator in the published pipeline.
The half-width exercise does not redo selection and does not establish calibration.
"""
from cc_load import files,flag,basic
import numpy as np,json
from scipy.stats import chi2
from math import pi
year_conversion=149597870700*648000/pi/1e3*1e6/(365.25*86400*1e9)
sky_clock=299792.458/year_conversion
baseline='SN150_ALVAREZ_PLANCK'
groups=['200225','225250','250280','280320','320355']
bundles={'all':([0,1,2,3,4],None),'lo':([0,1,2],.57),'hi':([3,4],.64),
         **{g:([i],None) for i,g in enumerate(groups)}}
def group(s):return groups.index(s['group'])
def bycol(tab,k):return np.array([w[k] for w in tab])
def shape(rows,ids,zref=None):
    ids0=sorted(set(group(e) for e in rows)&set(ids))
    raw=[e for e in rows if group(e) in ids0]
    if len(raw)<=len(ids0):return None
    z,t,d=[bycol(raw,k) for k in ('z1','t','dt')]
    g=np.array([group(e) for e in raw])
    inds=(g[:,None]==np.array(ids0)[None,:]).astype(float)
    w=d**-2
    def resid(v):return v-inds@((inds.T@(v*w))/(inds.T@w))
    x=resid(z);y=resid(t);S=w@x**2
    c=w*x/S
    slope=-c@t
    r=y+x*slope
    n=len(t)-len(ids0)-1
    order=np.argsort(z)
    z,c=z[order],c[order]
    kernel=np.cumsum(-c)[:-1]
    assert min(kernel)>-1.e-10 and max(abs(sum(c)),abs(sum(c*z)-1),abs(kernel@np.diff(z)-1))<1.e-10
    zeff=kernel@np.diff(z**2)/2
    def q(l):
        p=kernel*np.diff(z)
        f=np.cumsum(p)
        k=np.searchsorted(f,l)
        return z[k+1]-(f[k]-l)/kernel[k]
    # cross-check via weighted design matrix
    B=np.c_[inds,-bycol(raw,'z1')]/d[:,None]
    sol=np.linalg.lstsq(B,t/d,rcond=None)[0]
    assert abs(sol[-1]-slope)<1.e-10
    se=1/np.sqrt(S)
    if zref is None:zref=zeff
    cost=w@r**2
    res=dict(group_ids=ids0,n=len(t),zmean_usual=float(np.mean(z)),zmean_kernel=zeff,
             support90=[q(.05),q(.95)],slope=slope,sigma=se,redshift=zref,
             H=year_conversion/(slope*(1+zref)),
             H_interval_mapped=[year_conversion/((slope+h*se)*(1+zref)) if slope+h*se>0 else None for h in [1,-1]],
             rss_intercept=w@y**2,linear_chi=cost,df=n,
             upper_p_working=chi2.sf(cost,n) if n>0 else None,lower_p_working=chi2.cdf(cost,n) if n>0 else None,
             upper_p_half_width=chi2.sf(4*cost,n) if n>0 else None,
             sxx=S)
    return res,z,c,kernel
def table(rows):
    out={}
    for k,(ids,r) in bundles.items():
        y=shape(rows,ids,r)
        if y:out[k]=y[0]
    return out
def compare(rows):
    full=table(rows)
    for label,sets in [('bygroup',groups),('byhalf',['lo','hi'])]:
        x=[full[g] for g in sets if g in full]
        s=full['all']['slope']
        diff=sum(((k['slope']-s)/k['sigma'])**2 for k in x)
        assert abs(diff+sum(k['linear_chi'] for k in x)-full['all']['linear_chi'])<1.e-10
        full[label]=dict(extra_loss=diff,df=len(x)-1,tail=chi2.sf(diff,len(x)-1))
    return full
def robustness(rows):
    sel=[]
    for k in ['SminusA','SminusZ','SminusAll','onlyFlags','alt_age','drop_poor','red_cut']:
        if k=='SminusA':f=lambda r:basic(r) and r['z1']/r['dz1']>50 and r['dz1']<.01
        if k=='SminusZ':f=lambda r:basic(r) and r['t']/r['dt']>5 and r['dt']<1
        if k=='SminusAll':f=basic
        if k=='onlyFlags':f=flag
        # Keep selection rules separate from subsequent weighting.
        if k=='alt_age':f=lambda r:basic(r) and r['z1']/r['dz1']>50 and r['dz1']<.01 and r['t']/r['dt']>2.5 and r['dt']<2.
        if k=='drop_poor':f=lambda r:flag(r) and r['dt']<.8
        if k=='red_cut':f=lambda r:flag(r) and r['z1']>.53
        rows1=[r for r in rows if f(r)]
        res=compare(rows1)
        sel.append((k,res))
    return dict(sel)
def main():
    data=files()
    main=data[baseline]
    out={k:compare([r for r in v if flag(r)]) for k,v in data.items()}
    return dict(gyr_inv_km_s_Mpc=year_conversion,Mpc_per_Gyr_c=sky_clock,
               configs=out,quality=robustness(main))
if __name__=='__main__':print(json.dumps(main(),indent=2))
