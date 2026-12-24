"""Optimal entropy production with independent snapshots, equal bare variances.
Analytic segments vs independent quadrature, plus the protocol of Fig.5.
The reported times/speeds allow jumps of stiffness at the endpoints."""
from protocol import *
from math import sin,cos,asin,atanh,log,log1p
def frac(q,K):
    return min(2.,2*(K*(1-q)-1))/(1-q*q)**.5
def zones(Q,K,A):
    assert 0<Q<1 and K*(1-Q)>1
    a=max(0,min(1-2/K,Q))
    b=[0.,a,Q]
    for u,v in zip(b[:-1],b[1:]):
        if u<v and (frac(u,K)-A)*(frac(v,K)-A)<0:
            b.append(brentq(lambda x:frac(x,K)-A,u,v,xtol=1e-15))
    b=sorted(set(b))
    Z=[]
    for u,v in zip(b,b[1:]):
        if u>=v:continue
        x=.5*(u+v)
        if A<=frac(x,K):
            t=(asin(v)-asin(u))/A
            h=t*A*A/2;tag='constant_metric_speed'
        elif x<a:
            t=(v-u)/2;h=atanh(v)-atanh(u);tag='expansion_limit'
        else:
            t=log((K*(1-u)-1)/(K*(1-v)-1))/(2*K)
            h=K*(log1p(v)-log1p(u))-atanh(v)+atanh(u);tag='compression_limit'
        Z.append([u,v,t,h,tag])
    return sum(x[2]for x in Z),sum(x[3]for x in Z),Z
def best(Q,K,T):
    a=max(0,min(1-2/K,Q))
    peak=frac(a,K);low=min(frac(0,K),frac(Q,K))
    Tmin=zones(Q,K,peak+1)[0]
    Tgeo=asin(Q)/low
    if T<Tmin-1e-13:raise ValueError('unreachable')
    if abs(Tmin-T)<2e-14:
        A=peak
    elif T>=Tgeo:A=asin(Q)/T
    else:A=brentq(lambda z:zones(Q,K,z)[0]-T,low,peak,xtol=1e-15)
    return (Tmin,Tgeo,A,*zones(Q,K,A))
def check(Q,K,T):
    t0,tg,A,duration,H,Z=best(Q,K,T)
    speed=lambda q:min(2,2*(K*(1-q)-1),A*sqrt(1-q*q))
    p=[s[0]for s in Z][1:]
    t=quad(lambda x:1/speed(x),0,Q,points=p,epsabs=3.e-14)[0]
    cost=quad(lambda x:speed(x)/(2*(1-x*x)),0,Q,points=p,epsabs=3.e-14)[0]
    def rhs(t,y):
        a,b,c,s=y
        q=(b-a)/2;u=speed(q)
        k=(1+u/2)/(1-q);h=(1-u/2)/(1+q)
        return [2-2*k*a-.98*h*c,2-2*h*b-.98*k*c,.49*(2-k*a-h*b)-(k+h)*c,
                (1-k*a)**2/a+(1-h*b)**2/b]
    err=0;xy=[1,1,0,0];tim=0
    for u,v,d,Hb,label in Z:
        sol=solve_ivp(rhs,[tim,tim+d],xy,rtol=1.e-11,atol=1e-13,method='DOP853',
                      max_step=d/10,t_eval=np.linspace(tim,tim+d,11))
        assert sol.success
        xy=sol.y[:,-1];tim+=d
        err=max(err,abs((xy[1]-xy[0])/2-v),np.max(abs(sol.y[2])))
    err=max(err,abs(H-xy[3]))
    assert err<3e-9 and abs(T-t)<3e-12 and abs(cost-H)<1e-12
    return [Q,K,T,t0,tg,A,H,asin(Q)**2/(2*T),abs(T-t),abs(cost-H),err,len(Z)],Z
def run():
    rows=[];intervals=[]
    for f in [1.1,1.2,1.4,1.5,2,3,5]:
        Q=1-1/f
        for K in [1.02*f,1.35*f,1.8*f,3.*f,2.5]:
            if K<=f+1e-10:continue
            t0,tg=best(Q,K,100.)[:2]
            for z in [t0,t0+.2*(tg-t0),t0+.5*(tg-t0),t0+.95*(tg-t0),tg,1.2*tg]:
                r,d=check(Q,K,z);idx=len(rows)
                intervals.extend([[idx,*s]for s in d]);rows.append(r)
    for T in [1/4.19,.15,.155,.16,.17,.18,.21]:
        r,d=check(2/7,2.5,T);idx=len(rows)
        intervals.extend([[idx,*s]for s in d]);rows.append(r)
    save('bounded','Q K T T_min T_geo A EP geodesic time_err cost_err ODE_err n_parts',rows)
    save('zones','id start stop time cost rule',intervals)
    print('largest errors',np.max(np.array(rows)[:,8:11],axis=0))
    c=[]
    for f,g,K in [(1.4,4.19,2.5),(1.4,4.4,2.5),(1.5,4.19,3.),(1.5,3.7,3.),(2.,2.5,4.)]:
        Q=1-1/f;T=1/g
        def original(s):
            a,b=arc(s,f);return (g*b/a**2)**2/(2*(1-(1-1/a)**2))/g
        S=quad(original,0,1,epsabs=1e-14)[0]
        p,h=control(np.linspace(0.,1.,20001),f,g)[:2]
        t0,tg,A,_,hs,Z=best(Q,K,T)
        c.append([f,g,K,T,t0,tg,np.min(h),np.max(p),S,hs,1-hs/S if np.min(h)>=0 and np.max(p)<=K else '',asin(Q)**2/(2*T)])
    save('interpolation','kf gamma K T T_min T_geo k2_sample_min k1_sample_max cubic formal_min savings geodesic',c)
if __name__=='__main__':run()
