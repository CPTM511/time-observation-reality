"""An order-invariant witness for drifting conditional pre-read states.
All profiles are fixed. Its finite-sample formula uses no estimate of p."""
from external import *
from scipy.special import logsumexp
profile=list(product([.02,.05,.1,.2,.3,.4,.5,.65,.8,1.],[.01,.1,.2,.4,.7,1.],Bset))
def frame():
    i,j=np.indices((11,11)).reshape(2,-1)
    t,r,b=np.array(profile).T[:,:,None]
    _,u=coarse(np.ones((1,20),int),'two')
    h=t**(i+j)*r**abs(i-j)
    h/= (h@u)[:,None]
    F=1/(1/b+(1-1/b)*h)
    assert np.max(abs((1/F)@u-1))<8e-14
    assert np.min(F)>0 and np.max(F-b)<1.e-12
    return F,b.ravel()
def evidence(count,eps):
    A,b=frame();c=1.01*b
    lognum=np.log(c[:,None]-A)@count
    n=sum(count)
    def statistic(x,show=False):
        a=lognum-n*np.log(c-np.maximum(0,x-b*eps))
        if show:return profile[int(np.argmax(a))]
        return logsumexp(a)-log(len(a))
    cut=log(8/.005)
    u=1. if statistic(1.)<=cut else min(1.,brentq(lambda x:statistic(x)-cut,0,1)+1.e-10)
    return u,*statistic(u,True),statistic(u)
def run():
    data=[]
    for ms,u,B in read():
        group,y=coarse(B,'two')
        count=np.bincount(group,minlength=len(y))
        for eps in [0.,.01,.05]:
            r=evidence(count,eps)
            data.append([ms,len(u),eps,*r])
        print(ms,*[round(x[3],7)for x in data[-3:]])
    table('drift','ms n error upper leading_t leading_r leading_cap logE',data)
if __name__=='__main__':run()
