"""Sensitivity of Moreva et al. Fig. 3 to a fixed set of multiplicative gains.
No count likelihood can be recovered from the plot. Errors here are deterministic."""
from ledger import out,write
import numpy as np
from scipy.optimize import brentq
import csv
def extreme(x,r):
    # min x1*x2/(x3*x4) on a simplex intersected with a max norm box.
    l=np.maximum(x-r,0.)
    h=x+r
    if sum(l)>1+1e-14 or sum(h)<1-1e-14:return None
    m=max(l[0]+l[1],1-h[2]-h[3])
    a=max(l[0],m-h[1])
    b=min(h[0],m-l[1])
    d=np.clip((1-m)/2,max(l[2],1-m-h[3]),min(h[2],1-m-l[3]))
    p=min([a,b],key=lambda z:z*(m-z))
    y=np.maximum(np.array([p,m-p,d,1-m-d]),0.)
    assert abs(y.sum()-1)<1e-12 and max(abs(x-y))<r+1e-11
    return y
def ratio(y):
    if y[2]*y[3]<=1e-17:return np.inf
    return y[0]*y[1]/(y[2]*y[3])
def blocks(P,r):
    res=[]
    for x in P:
        l=extreme(x,r)
        if l is None:return None
        h=np.roll(extreme(np.roll(x,2),r),2)
        res.append([ratio(l),ratio(h),l,h])
    return res
def fit(P):
    lo=0;hi=.08
    def opt(r):
        z=blocks(P,r)
        if z is None:return False
        return max(a[0] for a in z)<=min(a[1] for a in z)
    assert opt(hi)
    for _ in range(54):
        m=(lo+hi)/2
        if opt(m):hi=m
        else:lo=m
    z=blocks(P,hi)
    low=[a[0]for a in z];high=[a[1]for a in z]
    lng=max(low);ung=min(high)
    g=np.clip(1.,lng,ung)
    return hi,g,int(np.argmax(low)),int(np.argmin(high))
def witness(P,r,g):
    rows=[]
    for i,(x,(_,__,a,b))in enumerate(zip(P,blocks(P,r+2e-10))):
        f=lambda t: a*(1-t)+b*t
        def residual(t):
            u,v,w,z=f(t)
            return u*v-g*w*z
        assert residual(0)<=0<=residual(1)
        q=f(brentq(residual,0.,1.,xtol=1.e-15))
        u,v,w,z=q
        t=np.arctan(np.sqrt(z/u))
        p=w/(w+u)
        back=np.array([(1-p)*np.cos(t)**2,p*np.sin(t)**2*g,p*np.cos(t)**2,(1-p)*np.sin(t)**2])
        back/=sum(back)
        assert max(abs(back-q))<1e-10 and min(q)>0
        rows.append([i+1,g,p,t,*q,max(abs(back-x)),max(abs(back-q))])
    return rows
def run():
    base=np.array([[float(r[k])for k in ('mm','pm','pp','mp')]for r in csv.DictReader((out/'fig3.csv').open())])
    px=np.loadtxt(out/'fig3pixels.csv',delimiter=',',skiprows=1,usecols=(3,4,7)).reshape(8,4,3,3)
    assert np.max(abs(px[:,:,1,2]-base))<1e-10
    r,g,i,j=fit(base);print('opt',r,g,i+1,j+1)
    write("gains_witness","point g initial_plus phase mm pm pp mp radius model_residual",witness(base,r,g))
    rows=[]
    for w in [.003,.005,.008,.01,.012,r,r+.000000001,.015,.02]:
        bs=blocks(base,w)
        for k,(a,b,*_)in enumerate(bs):
            rows.append([w,k+1,ratio(base[k]),a,b,max(o[0]for o in bs),min(o[1]for o in bs)])
    write("gains_intervals","radius point R local_low local_high joint_low joint_high",rows)
    # Independent +-2 pixels of axis intercept and end for each panel.
    # Refit after deleting each angle, for centered digitization.
    from itertools import product
    rows=[]
    for level in range(3):
        for v in product((-2.,2.),repeat=4):
            a=np.array([260.5+v[0]]*2+[564.5+v[2]]*2)
            b=np.array([31+v[1]]*2+[333.5+v[3]]*2)
            p=.5*(a-px[:,:,level,1])/(a-b)
            rr,gg,u,w=fit(p)
            rows.append([level,*v,rr,gg,u+1,w+1])
    print('perturb',min(z[5]for z in rows),max(z[5]for z in rows))
    write('gains_pixels','cut y0top ymax_top y0bottom ymax_bottom r gain i j',rows)
    rows=[]
    for k in range(8):
        x=np.arange(8)[np.arange(8)!=k]
        rr,gg,u,w=fit(base[x])
        print(k+1,round(rr,8),round(gg,6))
        rows.append([k+1,rr,gg,x[u]+1,x[w]+1])
    write('gains_loo','deleted r gain i j',rows)
if __name__=='__main__':run()
