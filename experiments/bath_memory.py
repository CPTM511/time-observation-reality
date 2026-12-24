"""Secondary checks of earlier information. All windows are within-file. No data-dependent tuning of main specification."""
from bath_analysis import *
def loss(M):
    idx=np.arange(len(M)-1)
    w=np.linalg.solve(M[np.ix_(idx,idx)],M[idx,-1])
    return np.r_[w,-1]
def pair_mse(mx,sub):
    a=mx[:,sub,:][:,:,sub]
    w=loss(a[list(TRAIN)].mean(0))
    return np.einsum("ijw,j,w->i",a,w,w),w
def compare(mx,lag1=2):
    idx=np.arange(mx.shape[1])
    e,b=pair_mse(mx,np.delete(idx,lag1))
    f,c=pair_mse(mx,idx)
    q=(e-f)/e
    return dict(MSE=e,MSElag=f,pc=100*q,avg=[np.mean(m[list(TEST)])for m in [e,f]],ratio=100*(1-f[list(TEST)].mean()/e[list(TEST)].mean()),w0=b,w1=c)
def simple(v,s=100):
    x,y,z=xyz(v,s)
    f=np.stack([np.ones_like(x),y,x,z],axis=1)
    return f@f.swapaxes(-2,-1)/x.shape[-1]
def pre(v,sec,honest=True):
    last=sec*100
    start=last+100
    moments=[]
    for a in v:
        t=np.arange(start,len(a)-100)
        c=np.r_[0,np.cumsum(a)]
        m=(c[t-100]-c[t-start])/last
        y=a[t]
        f=np.stack([np.ones_like(y),y,a[t-100],m,a[t+100]])
        moments.append(f@f.T/len(t))
    return compare(np.array(moments))
def deblock(v,sec):
    m=sec*100
    x=v.reshape(9,-1,m)
    y=x-x.mean(2)[:,:,None]
    a=simple(y.reshape(-1,m)).reshape(9,-1,4,4).mean(1)
    return compare(a)
def local(v,sec):
    m=100*sec
    moments=[]
    for a in v:
        t=np.arange(m,len(a)-100)
        c=np.r_[0,np.cumsum(a)]
        features=[np.ones_like(t,float),a[t],a[t-100]]
        # summaries over dyadic look-back intervals, always strictly earlier than t
        edges=[1,2,4,8,16,32,64,100,101,128,256,512,1024,2048,4096,8192,16384]
        l=0
        for h in [k for k in edges if k<m]+[m]:
            if l!=100 or h!=101:features.append((c[t-l]-c[t-h])/(h-l))
            l=h
        f=np.stack(features+[a[t+100]])
        moments.append(f@f.T/len(t))
    return compare(np.array(moments))
def oracle(v):
    def measure(z):
        q=np.array([ac(z,n)for n in [1,2,10,50,100,200,300,400,600,1000,1200,3000,6000]])
        a,b=q[4:6]
        r=b/a;f=1-a*a/b
        lag=np.array([1,2,10,50,100,200,300,400,600,1000,1200,3000,6000])/100
        return dict(obs=q,mixture=(1-f)*r**lag,first=a**lag,eta=f,sd=f**.5*z.std(),rho=r,T=-1/math.log(r))
    return [measure(z)for z in v]
def gaussian(v,seed=23122026):
    from scipy.signal import lfilter
    rng=np.random.default_rng(seed)
    md=oracle(v)
    loc=[];sim=[]
    for j,h in enumerate(md):
        g=h['rho']**.01
        xi=rng.normal(size=len(v[j]));xi[0]/=math.sqrt(1-g*g)
        slow=lfilter([math.sqrt(1-g*g)],[1,-g],xi)
        fast=rng.normal(size=len(xi))
        sim.append(v[j].std()*(math.sqrt(1-h['eta'])*slow+math.sqrt(h['eta'])*fast))
        loc.append([g,v[j].std(),h['eta']])
    a=split(np.array(sim),100)
    return dict(seed=seed,params=loc,avg=a['avg'],mem=a['mem'],classify=a['directions']['quartiles']['test'])
def main():
    v=center(data()[0])
    return dict(base=compare(simple(v)),additional=[dict(sec=t,**pre(v,t))for t in [1,2,5,10,30,60,120,300]],adjacent=[dict(sec=t,**local(v,t))for t in [2,3,5,10,30,60,120,300]],within=[dict(sec=t,**deblock(v,t))for t in [10,20,30,60,120,300,600,1200,1800]],noise=oracle(v),gaussian=gaussian(v))
if __name__=='__main__':put(main())
