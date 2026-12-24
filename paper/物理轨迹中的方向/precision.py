"""Non-commuting limits in an overdamped two-coordinate system.
Units of k_B.  The final cross covariance is measured in units of
the common initial variance.  No physical observation is read here."""
from protocol import *
from flint import acb,arb,ctx
from math import log,exp,asin,log1p
def gap(Q,T,K,r,eps,fn):
    assert 0<=r<1 and 0<Q<1 and K>=1 and T>0
    s,e,l=fn
    V=2-s(1-Q)-s(1+Q)
    S=l(1+2*(1-r)*T)-l(1-Q*Q)/2
    W=1-e(-(1-r*r)*S)
    z=W/(2*K*(1-r*r)*T)
    h=V*z*(3-z)/12-eps/W # eps is the error divided by |r|
    if h<0:h=0
    d=s(2+2*h)-s(2)
    lo=(1-r)/((1+r)*K)
    hi=1/(1-r)+2*T
    B=max(hi-1,1-lo)
    gam=0 if not r else min(r,2*r*r*B/lo)
    free=2*V/T
    lower=(free+4*d*d/T)/(1+gam)
    return free,lower,lower-free,z,gam
def certified():
    ctx.prec=200;Q=arb(2)/7;T=arb(100)/419;K=arb(5)/2
    A=(1-Q).sqrt();B=(1+Q).sqrt()
    def f(s,_):
        a=1+(A-1)*s;b=1+(B-1)*s
        return (2-A-B)*(2*s-1)*(A*B)/(a*b)*(-T*(1-s)*(1/(a*A)+1/(b*B))).exp()
    z=acb.integral(f,0,1)
    assert z.imag.contains(0)and z.real.rad()<arb('1e-42')
    assert 1-B*(B-1)/T>0 and 1/(A*A)+(1-A)/(T*A)<K
    o=Q.asin()/(2*T)
    assert 1-o>0 and (1+o)/(1-Q)<K
    rows=[['chi',0,z.real.str(40)],['independent',0,(Q.asin()**2/(2*T)).str(40)]]
    for i in [0,1,2,3,4,5,10]:
        r=arb(i)/1000
        vals=gap(Q,T,K,r,0,(lambda t:arb(t).sqrt(),lambda t:arb(t).exp(),lambda t:arb(t).log()))
        if i<=5:assert vals[2]>0
        rows.extend([[key,i/1000,v.str(40)if isinstance(v,arb)else str(v)]
            for key,v in zip(['free','lower','increment','z','gamma'],vals)])
    save('precision_certificate','quantity abs_r enclosure',rows)
    return float(z.real)
def transfer(Q,T,r):
    # Follow the exact diagonal variance paths of the uncoupled minimum.
    u=sqrt(1-Q)-1;v=sqrt(1+Q)-1
    def control(t,g):
        s=t/T;a=1+u*s;b=1+v*s
        h=r*r*g;D=a*a*b*b-h*h
        k=((1-a*u/T)*b*b-h*(1-b*v/T))/D
        l=((1-b*v/T)*a*a-h*(1-a*u/T))/D
        return k,l,a,b,(a*u+b*v)/T-(1-r*r)*(k+l)*g
    def rhs(t,y):
        g,heat=y
        k,l,a,b,dg=control(t,g)
        return [dg,-(k*a*u+l*b*v)/T]
    grid=np.linspace(0,T,201)
    sol=solve_ivp(rhs,[0,T],[0.,0.],rtol=2.e-13,atol=1.e-15,
        max_step=T/30,method='DOP853',t_eval=grid,dense_output=True)
    assert sol.success
    mat=np.array([control(t,g)for t,g in zip(grid,sol.y[0])])
    g=sol.y[0,-1];c=r*g
    ep=sol.y[1,-1]+log(1-Q**2-c*c)/2
    relaxation=-log1p(-c*c/(1-Q**2))/2
    def forward(t,y):
        a,b,c,f=y;k,l=control(t,sol.sol(t)[0])[:2]
        ds=(a+b-2*r*c)/(a*b-c*c)-2*(k+l)+k*k*a+l*l*b+2*r*k*l*c
        return [2-2*k*a-2*r*l*c,2-2*l*b-2*r*k*c,r*(2-k*a-l*b)-(k+l)*c,ds]
    test=solve_ivp(forward,[0,T],[1.,1.,0.,0.],rtol=2.e-13,atol=1.e-15,
                    max_step=T/30,t_eval=grid,method='DOP853')
    assert test.success
    err=max(np.max(abs(test.y[:2].T-mat[:,2:4]**2)),np.max(abs(test.y[2]-r*sol.y[0])),
            abs(test.y[3,-1]-ep))
    assert err<2.e-11
    return g,c,ep,relaxation,np.min(mat[:,:2]),np.max(mat[:,:2]),err
def run():
    x=certified()
    rows=[];rates=[]
    for Q,T,K in [(2/7,1/4.19,2.5),(.1,.15,2.),(.35,.7,3.),(.6,.8,4.),(.68,2.,4.)]:
        chi=transfer(Q,T,0)[0]
        if Q==2/7:assert abs(chi-x)<1e-14
        for r in [0,1.e-6,.0001,.001,.002,.004,.005,.01,.02,.1,.25,.49]:
            G=transfer(Q,T,r)
            F=gap(Q,T,K,r,0,(sqrt,exp,log))
            if not r:assert abs(F[0]-G[2])<1e-12
            rows.append([Q,T,K,r,chi,*G,*F,asin(Q)**2/(2*T)])
            for factor in [0,.05,.2,.5,.9,1.,1.1]:
                rates.append([Q,T,K,r,factor,chi,*gap(Q,T,K,r,chi*factor,(sqrt,exp,log))])
    save('precision','Q T K r chi g_final c_final EP after min_k max_k err free lower_or_right_limit gain_lb_or_limit z gamma independent',rows)
    save('precision_bounds','Q T K r ratio chi free lower gain_lb z gamma',rates)
    print(x,max(z[11]for z in rows))
if __name__=='__main__':run()
