"""Two optical controls for an unknown source distribution. Synthetic finite-grating check."""
from na_model import *
from scipy.optimize import brentq
from flint import arb as R,ctx
ctx.prec=130
def c(m):
    return (.5837*m**(2/3)-1.5)*4.24e-20
def args(m,v):
    a,b=optics(np.array([m]),np.array([v]),power=np.array([[60.,1.,60.]]))
    f=xi0(m,v)
    u=b.item()*np.sin(pi*f); z=.5*a[1].item()*np.cos(pi*f)
    return dict(m=m,v=v,b=a[1].item()/2,f=f,u=u,z=z,w=u*u-z*z,plus=(u-z)**2,minus=(u+z)**2,ratio=2*u*z/(u*u+z*z))
def proof():
    h=R('6.62607015e-34')
    d=R('133e-9')
    p=R.pi()
    def c1(m):return (R('.5837')*m.root(3)**2-R('1.5'))*R('4.24e-20')
    def params(m):
        v=139*c1(m)/c1(R(145))
        f=h*R('.98375')/(R('1.66053906892e-24')*m*d*d*v)
        rate=R('.001')/(R('.00054')*v*299792458*h)
        b=8*d*c1(m)*rate/(2*p).sqrt()
        u=-8*(2*p).sqrt()*2*p*R('4.45e-30')*m*1000/R('22.9897')*rate*f.sin_pi()
        z=b*f.cos_pi()
        return dict(v=v,fr=f,u=u,z=z,w=u*u-z*z,plus=(u-z)**2,minus=(u+z)**2,det=2*u*z/(u*u+z*z))
    a=params(R(145))
    low=R('162.67839161329');high=R('162.67839161331')
    f1=params(low)['w']-a['w'];f2=params(high)['w']-a['w']
    assert f1<0<f2
    b=params(R('162.67839161330 +/- 0.000000000011'))
    g=R('.3')*a['plus']/b['plus']
    assert 0<g<1 and a['det']<0<b['det'] and R('.3')*a['minus']<g*b['minus']
    return dict(signs=[str(f1),str(f2)],v1=str(a['v']),v2=str(b['v']),ratio1=str(a['det']),ratio2=str(b['det']),g=str(g))
def response(m,v,alpha,power):
    return np.array([signal(k,np.array([m]),np.array([v]),alpha=alpha,power=power)[:,0] for k in (0,1)])
def main():
    original=args(145.,139.)
    def other(m):return args(m,139*c(m)/c(145.))
    target=other(brentq(lambda x:other(x)['w']-original['w'],162.,163.))
    gridp=np.array([[a,b,67.86] for a in np.linspace(12.,75.,15)for b in np.linspace(1.,75.,150)])
    t0,x0=response(145.,139.,4.45,gridp)
    t1,x1=response(target['m'],target['v'],4.45,gridp)
    y0=response(145.,139.,-4.45,gridp)[1]
    y1=response(target['m'],target['v'],-4.45,gridp)[1]
    g=.3*original['plus']/target['plus']
    p0=.6*x0/t0;p1=2*g*x1/t1
    r0=.6*y0/t0;r1=2*g*y1/t1
    gap=abs(r0-r1)
    assert max(abs(t0-t1))<2.e-15 and max(abs(p0-p1))<1.e-12 and gap.max()>.01
    m,v,w=grid()
    f=xi0(m,v)
    # Loss of conditioning as one approaches exact Talbot resonance at fixed absorption per power.
    root=brentq(lambda m:other(m)['f']-1,145.,160.)
    cond=[]
    for z in [.1,.02,.005,.001,.0001]:
        k=brentq(lambda m:other(m)['f']-(1+z),145.,root)
        a=other(k)
        b=other(brentq(lambda m:other(m)['w']-a['w'],root,190.,xtol=1.e-13))
        A=np.array([[t['plus'],t['minus']]for t in [a,b]]).T
        A/=A.sum(axis=0)
        cond.append(dict(delta=z,m=[a['m'],b['m']],singular=np.linalg.svd(A,compute_uv=False),cond=np.linalg.cond(A)))
    return dict(first=original,second=target,g2=g,checks=proof(),N=len(t0),maxT=max(abs(t0-t1)),maxSame=max(abs(p0-p1)),maxReverse=gap.max(),power=gridp[gap.argmax()],ratio=summary(f),above=sum(f>1),massAbove=w[f>1].sum(),conditioning=cond)
if __name__=='__main__':emit(main())
