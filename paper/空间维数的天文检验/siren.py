"""GW170817. Likelihood ratios for one prespecified host at known sky position.
No strain reanalysis and no population, redshift or threshold inference."""
from inputs_gw import *
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
from scipy.special import expit
from math import log,exp,sqrt
z=.0098
center=10**((33.05-25)/5.)
scatter=.2*log(10)*np.hypot(.08,.10)
def reweight(y,D=4.,Rc=40.,n=1.,a=1.,host='sbf',gamma=0.,redshift=z,delta=0.,logs=False):
    r=Rc*(1+redshift);b=(D-4)/2
    if not (a>0 and n>0 and r>0 and b>=0):raise ValueError('not in monotone family')
    target=np.log(y/a)
    xlog=target.copy()
    if b:
        for _ in range(10):
            q=n*(xlog-log(r))
            f=xlog-target+(b/n)*np.logaddexp(0,q)
            xlog-=f/(1+b*expit(q))
            if max(abs(f))<5.e-14:break
        q=n*(xlog-log(r))
        assert max(abs(xlog-target+(b/n)*np.logaddexp(0,q)))<1.e-12
        slope=b*expit(q)
    else:slope=0.
    x=np.exp(xlog)
    Jinv=x/y/(1+slope)
    if host=='sbf':
        dev=(5*np.log10(x)+25-(33.05+delta))/np.hypot(.08,.10)
    elif host=='jensen':
        dev=(5*np.log10(x)+25-(33.023+delta))/np.hypot(.076,.09)
    elif host=='gauss':
        dev=(x-40.7)/np.hypot(1.4,1.9)
    elif host=='fundamental':
        dev=(x-44.)/7.5
    else:raise ValueError(host)
    ll=gamma*np.log(x/40)-.5*dev**2+np.log(Jinv)-2*np.log(y/40)
    return ll if logs else np.exp(ll)
def quantile(x,w,p=[.05,.1585,.5,.8415,.95]):
    idx=np.argsort(x);y=x[idx];u=w[idx]/sum(w)
    return np.interp(p,np.cumsum(u)-.5*u,y)
def neff(w):
    a=w/w.sum();return 1/np.sum(a*a)
def values(w,ref,logs=False):
    offset=0.
    if logs:
        offset=float(w.max());w=np.exp(w-offset)
    g=w.mean()/ref.mean()
    mass=np.max(w)/w.sum()
    r=np.array([u.mean()/v.mean()for u,v in zip(np.array_split(w,16),np.array_split(ref,16))])
    scale=exp(offset)
    return [g*scale,neff(w),mass,min(r)*scale,max(r)*scale,r.std(ddof=1)*scale/4,(log(g)+offset)/log(10)]
def summarize(y,angle):
    for tag,w in [('published',np.ones_like(y)),('remove_d2',1/y**2),
                  ('plus_sbf',reweight(y)*y**2)]:
        yield [tag,len(y),neff(w),*quantile(y,w),*quantile(angle,w),np.corrcoef(y[:-1],y[1:])[0,1]]
def main():
    primary=[];scales=[];robust=[];cross=[];summary=[];post=[]
    for spin in h:
        y,c=read17(spin)
        t=list(summarize(y,np.degrees(np.arccos(c))))
        primary+=[[spin,*r]for r in t]
        print(spin,'Mpc',*[np.round(x[3:8],3)for x in t],flush=True)
        ref=reweight(y)
        refq=np.arange(601)/500+.6
        for a in refq:
            w=reweight(y,a=a)
            scales.append([spin,a,*values(w,ref)])
        curve=np.array(scales[-len(refq):],object)
        rel=curve[:,2].astype(float)
        peak=refq[np.argmax(rel)]
        for lower,upper,prior in [(1.,1.5,0),(1.,1.8,0),(1.,1.8,-1),(.6,1.5,0)]:
            m=(refq>=lower-1.e-10)&(refq<=upper+1.e-10)
            a=refq[m];postw=rel[m]*a**prior
            F=cumulative_trapezoid(postw,a,initial=0.)
            v=np.interp([.05,.5,.9,.95],F/F[-1],a)
            post.append([spin,lower,upper,prior,peak,*v])
        print('ratio',[(a,round(float(reweight(y,a=a).mean()/ref.mean()),5),round(float(neff(reweight(y,a=a)))))for a in [1.,1.05,1.1,1.15,1.2,1.3]])
        for host,gamma,delta in [('sbf',0,0),('sbf',-1,0),('sbf',2,0),('sbf',0,-.1),('sbf',0,.1),('gauss',0,0),('jensen',0,0),('fundamental',0,0)]:
            u=reweight(y,gamma=gamma,host=host,delta=delta)
            for a in [.9,1.,1.05,1.1,1.15,1.2,1.25,1.3]:
                w=reweight(y,a=a,gamma=gamma,host=host,delta=delta)
                robust.append([spin,host,gamma,delta,a,*values(w,u)])
        for D in [4.2,5.,6.,7.,10.]:
            for n in [.5,1.,2.,4.,10.]:
                for a in [.97,1.,1.03]:
                    u=reweight(y,a=a)
                    for Rc in [10,20,30,40,50,60,80,100,150,200,300,500,1000,3000,10000]:
                        w=reweight(y,D,Rc,n,a,logs=True)
                        A=a*(1+(center/(Rc*(1+z)))**n)**((D-4)/(2*n))
                        cross.append([spin,D,n,a,Rc,A,*values(w,u,True)])
                    # Broad scan, locate every crossing, do not assume monotonicity.
                    def fun(t):return reweight(y,D,exp(t),n,a).mean()/u.mean()
                    grid=np.linspace(log(1.),log(1.e7),50)
                    v=np.array([fun(t)for t in grid])
                    for level in [.1,.5]:
                        loc=np.where((v[1:]-level)*(v[:-1]-level)<0)[0]
                        if not len(loc):continue
                        for j in loc:
                            R=exp(brentq(lambda t:fun(t)-level,*grid[j:j+2]))
                            w=reweight(y,D,R,n,a)
                            summary.append([spin,D,n,a,level,len(loc),R,*values(w,u)])
        print('cross',[(row[2],row[4],round(row[6],2),round(row[8]))for row in summary if row[0]==spin and row[1]==5. and row[3]==1.],flush=True)
    tail=' ratio ESS largest part_min part_max scatter log10ratio'
    save('posterior','spin analysis n neff y05 y1585 y50 y8415 y95 i05 i1585 i50 i8415 i95 lag1',primary)
    save('scales','spin factor'+tail,scales)
    save('sensitivity','spin method gamma delta_mag factor'+tail,robust)
    save('cosmic','spin D n calibration Rc factor_ref'+tail,cross)
    save('crossing','spin D n calibration reference crossings Rc'+tail,summary)
    save('prior','spin low high power likelihood_peak q05 q50 q90 q95',post)
if __name__=='__main__':main()
