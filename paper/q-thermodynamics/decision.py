"""Two relaxations with identical equal-time laws, positive dissipations in
both directions, and no common ordering of direction-reading performance.
Certified quadrature via Arb plus an explicit polynomial tail bound."""
from protocol import *
from flint import acb,arb,ctx
from math import exp,sqrt,sinh,cosh,log
from scipy.integrate import quad
from scipy.linalg import eigvalsh
def problem(r,q,T):
    d=(-2*T).exp();p=q*d
    b=((1-p*p)/(1-q*q)).log()/2
    H=((1-q*q)*(1-p*p)).sqrt().sqrt()
    C=1-(q*q+3*p*p)/4
    A=q*q-p*p;delta=(q*p)**2*(1-2*d*(2*r*T).cosh()+d*d)
    assert delta>0 and C>0 and 4*C>A>0
    return p,b,H,C,A,delta
def enclose(r,q,T,n,odds,stop=512):
    p,b,H,C,A,D=problem(r,q,T)
    k=odds.log()
    def f(t,analytic):
        a=t*t+arb(1)/4
        z=C+A*t*t+acb(0,1)*A*t+D*a*a
        return ((acb(0,1)*(n*b-k)*t).exp()*
             (H/z.sqrt(analytic=analytic))**n)/a
    # A smooth phase, no real-axis branch cuts. Split the real line into dyadic boxes.
    bound=[0,1,2,4,8,16,32,64,128,256,512]
    assert stop in bound
    result=acb(0)
    for x,y in zip(bound,bound[1:]):
        if x>=stop:break
        result+=acb.integral(f,x,y,abs_tol=1.e-19,rel_tol=1.e-17)
    fac=1/(2*arb.pi()*(k/2).cosh())
    h=fac*(H/D.sqrt())**n/((2*n+1)*arb(stop)**(2*n+1))
    z=fac*result.real
    assert z.rad()<arb('1e-12')
    return z+arb(0,h),h
def direct(r,q,T,n,odds):
    # Independent check. Start instead from the full 4-dimensional Gaussian
    # endpoints and integrate the characteristic function of the log score.
    d=exp(-T)
    p=q*d*d
    U=d*np.array([[cosh(r*T),-sinh(r*T)],[-sinh(r*T),cosh(r*T)]])
    W=np.eye(2)-U@U;assert np.linalg.eigvalsh(W)[0]>0
    H=lambda q:np.diag([1-q,1+q])
    A=H(q);B=H(p)
    P=np.block([[A,A@U],[U@A,W+U@A@U]])
    Q=np.block([[W+U@B@U,U@B],[B@U,B]])
    assert np.max(abs(P[2:,2:]-B))<2.e-13
    alpha=eigvalsh(P,Q)
    kl=np.sum(alpha-1-np.log(alpha))/2
    back=np.sum(1/alpha-1+np.log(alpha))/2
    phase=-np.sum(np.log(alpha))/2
    x=1-1/alpha
    def prob(roots):
        def f(t):
            y=1-1j*t*roots
            return np.imag(np.exp(1j*t*(n*phase-log(odds))-(n/2)*np.log(y).sum()))/t
        w=n*phase-log(odds)
        def amp(t):
            return np.exp(-(n/2)*np.log(1-1j*t*roots).sum())/t
        v=quad(f,0,1,epsabs=1e-13)[0]
        for mode,part in [('cos',np.imag),('sin',np.real)]:
            v+=quad(lambda t:part(amp(t)),1.,np.inf,weight=mode,wvar=w,
                    epsabs=1.e-12,limlst=300,limit=500)[0]
        return .5+v/np.pi
    hit=prob(x*alpha);fp=prob(x)
    return (1-hit+odds*fp)/(1+odds),kl,back,hit,fp
def audit():
    rows=[];ctx.prec=116
    q=arb(4)/5;T=arb(1)/4
    for n in [1,2,3,5]:
        for k in [1,4,9]:
            count=[]
            for R in [2,9]:
                r=arb(R)/10
                p,b,H,C,A,D=problem(r,q,T)
                z,tail=enclose(r,q,T,n,arb(k))
                calc,kl,back,hit,fp=direct(R/10,.8,.25,n,k)
                g=H/(C+D/16).sqrt()
                assert abs(float(z)-calc)<float(tail)+5e-10
                assert abs(float(b)-kl)<1e-11
                rows.append([R/10,n,k,float(b),back,float(g),z.str(16),float(tail),calc,hit,fp])
                count.append(z)
            assert count[0]<count[1] or count[0]>count[1]
            print(n,k,*[t.str(11)for t in count])
            if k==4:assert (count[0]>count[1])==(n<3)
    save('decision','r n reverse_odds d_forward d_reverse root_affinity bayes_error tail_bound direct hit_forward false_forward',rows)
if __name__=='__main__':audit()
