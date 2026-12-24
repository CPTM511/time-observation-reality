"""Stress test with deterministic bounded phase-time displacement, bounded asymmetric false counts,
and a precise uniform Y gate. Calibrated conditional bounds suffice, no independence of error signs.
"""
from dust_duet import *
from dust_tails import good,tail
def stress(u,bg):
    # m=4, h=5 pi / 8, eta=0.15, tau=2, D*=2.5, p=0.01.
    shift=arb(u)/1000;bias=arb(bg)/1000000;e=arb(15)/100
    half=arb(1)/2
    h=arb.pi()*5/8
    t=(h/4).sin()
    a=poly(4,((half+shift)*h/2).sin()/t)**2/poly(4,1/t)**2
    b=poly(4,((2*(1-e)-half-shift)*h/2).sin()/t)**2/poly(4,1/t)**2
    q=e*(a+bias);r=e*(b/100)*(1-bias)
    if not q<r:return dict(u=u,bg=bg,q=float(q),r=float(r),n=None)
    low=1;high=2
    while not good(high,float(q),float(r))[0]:high*=2
    while high-low>1:
        mid=(high+low)//2
        if good(mid,float(q),float(r))[0]:high=mid
        else:low=mid
    n=high;ok,k=good(n,float(q),float(r))
    assert ok
    al,ah,x=tail(n,k,q,1);bl,bh,y=tail(n,k-1,r,-1)
    assert ah<arb(1)/20 and bh<arb(1)/5
    return dict(u=u,bg=bg,q=float(q),r=float(r),n=n,k=k,alpha=float(ah),beta=float(bh))
if __name__=='__main__':
    print(json.dumps([stress(u,bg)for u in [0,5,10,20,50,100,150,200] for bg in [0,100,1000,5000]],allow_nan=False))
