"""Design a two-component null using the signed, not absolute, first harmonic.
Design on a 1 kDa, .25 mW grid. No actual source line selection is assumed here.
"""
from na_model import *
def fringe(M,P,V=158.,**opts):
    v=V*np.ones_like(M)
    power=np.array([[61.62,x,67.86] for x in P])
    T=signal(0,M,v,power=power,**opts)
    a=2*signal(1,M,v,power=power,**opts)/T
    return a,T
def mix(A,d):
    # d is a per-component multiplicative factor or the first derivative wrt loss
    x,y=np.maximum(A,0.),np.maximum(-A,0.)
    x=x[:,:,None];y=y[:,None,:]
    with np.errstate(invalid='ignore',divide='ignore'):
        return np.nan_to_num(x*y/(x+y))*(d[None,:,None]-d[None,None,:])
def measure(P,m,g,V=158.,**opts):
    a,t=fringe(m,np.array([P]),V,**opts)
    q=g*t[0]
    q/=q.sum()
    D=clock(1,m,V*np.ones_like(m),nz=501,zmax=10.)
    r=np.exp(-D/2.84)
    return dict(m=m,V=V,P=P,incoming=g,T=t[0],weights=q,A=a[0],D=D,R=r,residual=q@a[0],damped=(q*a[0])@r,derivative=-(q*a[0])@D)
def design():
    mass=np.arange(145.,196.)
    p=np.arange(1.,70.251,.25)
    A,T=fringe(mass,p)
    D=clock(1,mass,158.*np.ones_like(mass),nz=501,zmax=10.)
    r=np.exp(-D/2.84)
    md=mix(A,-D);mr=mix(A,r)
    out={}
    for name,y in [('finite',mr),('slope',md)]:
        k,i,j=np.unravel_index(abs(y).argmax(),y.shape)
        w=np.array([-A[k,j],A[k,i]])
        g=w/T[k,[i,j]]
        g=g/g.sum()
        M=mass[[i,j]];P=p[k]
        nominal=measure(P,M,g)
        assert abs(nominal['residual'])<1.e-14
        z={'nominal':nominal,'text':measure(P,M,g,**BRANCH),'gridmax':abs(y[k,i,j]),'powers':p,'best_each':np.abs(y).max(axis=(1,2))}
        z['errors']={}
        for s in [-1,1]:
            cases={'power':(P+.25*s,M,g,158.,{}),'shares':(P,M,g+s*.01*np.array([1.,-1.]),158.,{}),'alpha':(P,M,g,158.,dict(alpha=4.45+s*.05)),'speed':(P,M,g,158.+s,{}),'mass':(P,M+s,g,158.,{}),'abs':(P,M,g,158.,dict(abslevel=1+s*.01))}
            for tag,(q,m,pr,v,opt) in cases.items():z['errors'][f'{tag}_{s}']=measure(q,m,pr,v,**opt)
        out[name]=z
    return out
if __name__=='__main__':emit(design())
