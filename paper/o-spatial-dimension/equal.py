"""Inverse on an equal log-distance mesh. Uses mpmath, with inputs and
reconstruction cross-checked against dimension.py. Indexing starts at zero."""
from dimension import *
import mpmath as mp
from random import Random
def curve(t,b,n,r,a=0,c=0):
    return a+c*t+b/n*mp.log1p(mp.exp(n*(t-r)))
def diff(x):
    return [b-a for a,b in zip(x,x[1:])]
def differences(y,j):
    for _ in range(j):y=diff(y)
    return y
def test(y,j):
    x,h,z=differences(y,j)
    return (min(x,h,z)>0 and h*h>x*z and (j==2 or h>x and z>h)
            and (j or x+z>2*h))
def invert(y,mode,t0,d):
    assert len(y)==3+mode and d>0
    if not test(y,mode):raise ValueError("infeasible")
    x,h,z=differences(y,mode)
    def pos(x):return mp.log(mp.expm1(x))
    def neg(x):return mp.log(-mp.expm1(-x))
    def check(w):
        a,b,c=[w*v for v in (x,h,z)]
        if mode==0:return 2*pos(b)-pos(a)-pos(c)
        if mode==1:return pos(b)+neg(b)-neg(a)-pos(c)
        return 2*neg(b)-pos(a)-pos(c)
    l=mp.mpf(0);u=mp.mpf(1)
    while check(u)>0:u*=2
    for _ in range(mp.mp.prec):
        mid=(l+u)/2
        if check(mid)>0:l=mid
        else:u=mid
    w=(l+u)/2
    a=c=mp.mpf(0)
    if mode==2:
        p,q,v=[1/mp.sqrt(mp.expm1(w*k))for k in (x,h,z)]
        u=mp.acosh((p+v)/(2*q))
        s=mp.asinh((v-p)/2)
        n=2*u/d;r=t0+2*d-2*s/n
        c=(y[1]-y[0]-curve(t0+d,n/w,n,r)+curve(t0,n/w,n,r))/d
        a=y[0]-c*t0-curve(t0,n/w,n,r)
    elif mode==1:
        Z=[mp.exp(w*(x-y[0]))for x in y]
        T=(Z[2]-Z[1])/(Z[1]-Z[0])
        B=(Z[1]-Z[0])/(T-1);A=1-B
        n=mp.log(T)/d;r=t0+mp.log(A/B)/n
        a=y[0]+mp.log(A)/w
    else:
        n=(pos(w*y[1])-pos(w*y[0]))/d
        r=t0-pos(w*y[0])/n
    return n/w,n,r,a,c
def run():
    rng=Random(20261223)
    mp.mp.dps=90
    def randv(lo,hi):return mp.mpf(rng.randint(lo,hi))/100
    rows=[]
    for j in range(3):
        for i in range(64):
            b,n,r=randv(5,230),randv(20,520),randv(-150,150)
            a=randv(-30,30)if j else mp.mpf(0)
            c=randv(-40,40)if j==2 else mp.mpf(0)
            p=b,n,r,a,c;d=randv(28,95);t0=randv(-125,0)
            t=[t0+k*d for k in range(j+5)]
            y=[curve(x,*p)for x in t]
            rec=invert(y[:3+j],j,t0,d)
            err=max(abs(x-v)for x,v in zip(p,rec))
            outside=max(abs(curve(z,*rec)-v)for z,v in zip(t,y))
            d64=signal(np.array(t,float),*map(float,rec))
            r64=np.max(abs(d64-np.array(y,float)))
            rows.append([j,i,*map(float,p),float(t0),float(d),float(err),float(outside),r64])
    assert max(r[-3]for r in rows)<1e-48 and max(r[-1]for r in rows)<1e-12
    print('max',np.amax(np.array(rows)[:,-3:],axis=0))
    save('equal','drift draw b n r a c t0 step recovered_abs full_error binary64',rows)
    # Robust violation: two positive, sharp changes separated by two grid steps.
    r=np.arange(-2.,3.)
    y=signal(r,.25,12.,-1)+signal(r,.25,12.,1)
    u,v,w=np.diff(y,2)
    # both outer bounds positive, then compare the squared middle to their product
    eps=(u*w-v*v)/(4*(2*v+u+w))
    assert (v+4*.01)**2<(u-4*.01)*(w-4*.01)
    save('twoturn','t ratio log second sufficient_epsilon_below',
         [[r[i],np.exp(z),z,np.diff(y,2)[i-1]if 0<i<4 else None,eps]for i,z in enumerate(y)])
    print('double',u,v,w,eps)
if __name__=='__main__':run()
