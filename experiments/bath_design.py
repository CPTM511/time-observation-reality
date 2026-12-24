"""Simple robust tests derived from ternary spectral inequalities; only artificial design used for tuning."""
from bath_rotor import *
from scipy.optimize import minimize
z=np.arange(-1,2)
i,j,k=np.meshgrid(z,z,z,indexing='ij')
A=j*(i+k)/2;B=i*k;W=abs(j)*(abs(i)+abs(k))/2;P0=abs(j);P1=(abs(i)+abs(k))/2
def score(t,m,n,p,x):
    c=(1-t)*n**t;d=t*n**(t-1);e=c+d-1
    return (2-t)*m**(t-1)*A-(1-t)*m**(t-2)*B - c*(x*P0+(1-x)*P1)-d*W+e*(2*p*(x*P0+(1-x)*P1)-p*p)
def ext(q,params,eps=0):
    t,m,n,p,x,y,tau=params
    H=score(t,m,n,p,x)
    y=y/(-H.min())
    D=H.max()-H.min()
    R=(1+y*H)/(1+y*D*eps)
    log=np.log(R)
    d=R**(-tau)
    c=np.sum(q*d)+eps*np.ptp(d)
    return dict(pars=params,eps=eps,H=H,mean=(q*H).sum(),change=D,maxTV=np.sum(q*H)/D/2,growth=(q*log).sum(),slope=y,minimum=R.min(),eta=np.sum(q*d),total=c,logN=(tau*np.log(20)+np.log(5)),need=(tau*np.log(20)+np.log(5))/(-np.log(c)) if c<1 else None,R=R)
def optimize(q,eps,initial=None):
    def fn(params):
        o=ext(q,params,eps)
        return 1e4*np.log(o['total'])/o['logN']
    sol=[]
    if initial is None:initial=[.4,.668,.109,.65,.22,max(.006,.24-105*eps),.73]
    for t in [.25,.4,.46,.5,.7]:
        u=list(initial);u[0]=t
        s=minimize(fn,u,method='L-BFGS-B',bounds=[(.025,.975),(.05,1),(.001,1),(.01,.99),(-8,8),(.0001,.97),(.01,10)],options={'ftol':1e-14,'gtol':1e-8,'maxiter':1000})
        sol.append(s)
    ans=min(sol,key=lambda s:s.fun)
    return ext(q,ans.x,eps)
if __name__=='__main__':
    q,e=model()
    for eps in [0,.0005,.001,.002,.0025,.003,.0035,.004,.005]:
        o=optimize(q,eps)
        print(eps,np.round(o['pars'],6),o['need'],o['growth'],o['maxTV'])
