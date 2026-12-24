"""Independent finite-lattice pulse propagation, no scattering matrix or CFT.
Write psi_j=i^j*a_j. Real a evolves under a nearest-neighbour skew operator.
The bond current is 2*t_j*a_j*a_{j+1}. Time in lattice units.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from microscopic import write,cutpoints
from scattering import clocks,require

def propagate(m,delta,width_scale,dt=.5,extra=0):
    cuts=cutpoints(m)
    sigma=width_scale*m
    center=-(3*m+7*sigma)
    top=6*m/(1-delta)+13*sigma+14
    L=int(np.ceil(3*m+18*sigma+8*m+40+extra))
    i=np.arange(-L,L+2)
    b=i[:-1]
    u=np.where(abs(b)<3*m,.5*(1-delta*np.cos(np.pi*b/(6*m))**6),.5)
    a=np.exp(-.5*((i-.5-center)/sigma)**2)
    a/=np.linalg.norm(a)
    sites=np.r_[cuts,-cuts]+L
    steps=int(np.ceil(top/dt))
    flow=np.empty((steps+1,len(sites)))
    time=np.arange(steps+1)*dt
    maxerr=0.
    for it in range(steps+1):
        flow[it]=2*u[sites]*a[sites]*a[sites+1]
        if it==steps:break
        # Taylor degree 16 via Horner. Operator norm <=1, dt <=1/2.
        w=a
        for order in range(16,0,-1):
            outcome=a.copy()
            weight=dt/order
            outcome[1:]+=weight*(u*w[:-1])
            outcome[:-1]-=weight*(u*w[1:])
            w=outcome
        a=w
        if it%64==0 or it==steps-1:maxerr=max(maxerr,abs(a@a-1))
    require(maxerr<1e-10,'norm')
    tmax=[];tmean=[]
    for j,f in enumerate(flow.T):
        k=int(np.argmax(f))
        require(3<=k<len(f)-3,('pulse boundary',k))
        coeff=np.polynomial.polynomial.polyfit(np.arange(-3,4),f[k-3:k+4],6)
        roots=np.polynomial.polynomial.polyroots(np.polynomial.polynomial.polyder(coeff))
        near=[z.real for z in roots if abs(z.imag)<1e-9 and abs(z.real)<.75]
        require(len(near)==1,('nonisolated pulse',k,near))
        tmax.append((k+near[0])*dt)
        tmean.append((time@f)/np.sum(f))
    return (np.array(tmax),np.array(tmean),maxerr,
            float(min(np.sum(flow,axis=0)*dt)),float(max(np.sum(flow,axis=0)*dt)))
def compare(m,p,width,dt=.5,extra=0):
    k,h,norm,low,high=propagate(m,p,width,dt,extra)
    N,radar,cont=clocks(m,p,cutpoints(m))
    def radar_of(v):
        diff=v[:6]-v[6:]
        return N[:,None]*abs(diff[:,None]-diff[None,:])/m
    peak=radar_of(k);mean=radar_of(h)
    select=~np.eye(6,dtype=bool)
    meta=dict(m=m,delta=p,width=width,dt=dt,extra=extra,norm=norm,min_charge=low,max_charge=high,
        peak_err=np.max(abs(peak[select]/radar[select]-1)),
        mean_err=np.max(abs(mean[select]/radar[select]-1)))
    table=[]
    for i in range(6):
        for j in range(6):
            if i==j:continue
            table.append(dict(m=m,delta=p,width=width,dt=dt,extra=extra,i=i,j=j,
                ref=radar[i,j],peak=peak[i,j],mean=mean[i,j],tpeak_i=k[i],tpeak_rev_i=k[i+6],
                tmean_i=h[i],tmean_rev_i=h[i+6]))
    return meta,table
def main():
    setups=[(m,p,w)for p in (0.,.35,.55)for w in (.4,1.,1.6) for m in (4,8,16,32,64)]
    setups+=[(m,.35,w,.25,0) for m in (8,64)for w in (.4,1.,1.6)]
    setups+=[(m,.35,w,.5,10*m)for m in (8,64)for w in (.4,1.,1.6)]
    meta=[];rows=[]
    for pars in setups:
        record,run=compare(*pars)
        rows+=run;meta.append(record)
        if pars[0]==64:print(pars,record['peak_err'],record['mean_err'],record['norm'],flush=True)
    write('wave_check',meta);write('wave_times',rows)
if __name__=='__main__':main()
