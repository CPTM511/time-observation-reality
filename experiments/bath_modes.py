"""Compare a stationary reversible Gaussian mixture, fit using only the training files, with direct temporal regression.
This is exploratory. All orders and timing choices observed in source are frozen for this script."""
from bath_memory import *
from scipy.signal import correlate
from scipy.optimize import nnls,minimize_scalar
from scipy.linalg import toeplitz
def cov(v):
    k=len(v)
    return correlate(v,v,mode='full',method='fft')[k-1:k+4000]/np.arange(k,k-4001,-1)
def loadm(c,step):
    lags=np.unique(np.round(np.geomspace(1,3200,120)).astype(int))
    lags=np.array([v for v in lags if v not in [s for n in LAGS for s in [n,2*n]]])
    y=c[lags]/c[0]
    def norms(T):return np.exp(-(lags[:,None]/100)/np.asarray(T)[None,:])
    if step==0:
        r=minimize_scalar(lambda r:np.sum((np.exp(-lags/(100*math.exp(r)))-y)**2),bounds=(-10,10),method='bounded')
        tau=np.array([math.exp(r.x)]);w=np.ones(1)
    else:
        tau=np.r_[1e-5,2.**np.arange(-9,11,step)]
        w,err=nnls(np.vstack((norms(tau),np.ones(len(tau))*100)),np.r_[y,100],maxiter=10000)
        w/=w.sum()
    assert np.all(w>=0)
    z=np.arange(4001)
    return dict(lags=lags,tau=tau[w>1e-10],w=w[w>1e-10],c=np.exp(-z[:,None]/(100*tau))@w*c[0])
def specs(l=100,mode=0):
    u=[(0,1)]
    if mode==1:u+=[(100,101)]
    if mode==2:u+=[(101,201)]
    if mode==3:u+=[(101,201),(100,101)]
    if mode in [4,5]:
        a=[1,2,4,8,16,32,64,100,101,128,256,512,1024,2048,3000]
        u+=[(i,j) for i,j in zip(a,a[1:]) if i!=100]
        if mode==5:u.append((100,101))
    u+=[(-l,1-l)]
    return u
def statsx(x,sp):
    b=max(100,max(j for i,j in sp)-1)
    t=np.arange(b,len(x)+min(i for i,j in sp))
    c=np.r_[0,x.cumsum()]
    F=np.array([(c[t-i+1]-c[t-j+1])/(j-i)for i,j in sp])
    return F@F.T/len(t)
def pred(cov):
    return np.linalg.solve(cov[:-1,:-1],cov[:-1,-1])
def mse(C,coef):
    w=np.r_[coef,-1]
    return (w@C)@w
def evalit(v,ca,mode):
    sp=specs(mode=mode)
    emp=np.array([statsx(x,sp)for x in v])
    a=emp[:4].mean(0);b=emp[4:].mean(0)
    def report(H):
        coef=pred(H)
        return dict(w=coef,avg=mse(b,coef),file=mse(emp,coef),expect=mse(H,coef))
    out=dict(sp=sp,direct=report(a))
    for k,g in ca.items():
        # covariance of consecutive interval means, lag zero = current
        idx=[np.arange(i,j)for i,j in sp]
        cc=np.array([[g['c'][abs(i[:,None]-j)].mean()for i in idx]for j in idx])
        out[k]=report(cc)
    return out
def main():
    v=center(data()[0])
    ac=np.array([cov(x)for x in v])
    ca={'single':loadm(ac[:4].mean(0),0),'octave':loadm(ac[:4].mean(0),1),'fine':loadm(ac[:4].mean(0),.25)}
    info=[evalit(v,ca,j)for j in range(6)]
    lag=sorted(set(LAGS+[1,60,300,400,800,1500,1600]+[2*j for j in LAGS]))
    out=dict(lags=lag,info=info,a=ac[:4].mean(0)[lag]/ac[:4].mean(0)[0],b=ac[4:].mean(0)[lag]/ac[4:].mean(0)[0])
    for k,f in ca.items():
        u=f['c']/f['c'][0];b=ac[4:].mean(0)/ac[4:].mean(0)[0]
        out[k]=dict(tau=f['tau'],w=f['w'],lagfit=f['lags'],values=u[lag],rmse=np.sqrt(np.mean((u[lag]-b[lag])**2)))
    return out
if __name__=='__main__':put(main())
