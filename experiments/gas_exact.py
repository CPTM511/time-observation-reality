"""Positive mass, isotropic, spatially flat Einstein--Vlasov backgrounds. Synthetic.
Each p_i is a conserved comoving momentum; X_i/sqrt(1+p_i^2) is its
particle weight, with 8*pi*G/3=1, c=1 and rest mass=1. No vacuum term.
Intervals are python-flint/Arb exterior bounds, including a Cauchy Taylor tail.
"""
from flint import arb as A, arb_series as S, arb_poly as P, arb_mat as Mat, ctx
from functools import lru_cache
from fractions import Fraction as F
import json
powers=(-8,-6,-5,-4,-3,-2,-1,0,1,3)
lab=["number","early","B_start_squared","B_end_squared","d_eta","volume","pair","duration","delay_1","delay_2"]
def setup(order=92,bits=224):
    ctx.cap=order
    ctx.prec=bits
    panels.cache_clear()
@lru_cache(None)
def panels(exponents):
    p=[A(2)**i for i in exponents]
    q=[(1+v*v).rsqrt() for v in p]
    small=lambda a:[s*(a*a+v*v).sqrt() for s,v in zip(q,p)]
    linear=[q,[v*s for v,s in zip(p,q)],small(A(1)/32),[A(1)]*len(p)]
    segments=[]
    for j in range(-5,0):
        for r in range(8,16):
            a0=A(2)**j*r/8
            z=S([a0,a0])
            z2=z*z
            inv=z.inv()
            g=[(z2+x*x).sqrt()*y for x,y in zip(p,q)]
            # |x|<=1/2 for a=a0(1+x). Endpoint x=1/r <=1/8.
            rem=A(0,2*10**14*(A(2)/r)**ctx.cap)
            segments.append((a0,A(1)/r,[S([1]),z,inv,inv*inv,z2*z2],g,rem))
    return linear,segments
def sumprod(x,y):
    return sum(a*b for a,b in zip(x,y))
def integrate(base,scale,area,old,prior=None):
    # values are M,T,L1,L2,H0 (volume),H1,H2,H3,J. Differentiate
    # H_i'=i M' H_{i-1}, J'=H0' H3. Here primes refer to x.
    f=[scale*b for b in base]
    v=[z.integral()+b for z,b in zip(f,old)]
    for r in (1,2,3):
        g=scale*(v if prior is None else prior)[r+3]
        if prior is not None:g+=area[0]*v[r+3]
        v.append((r*g).integral()+old[4+r])
    h=f[4]*(v if prior is None else prior)[7]
    if prior is not None:h+=area[1]*v[7]
    v.append(h.integral()+old[8])
    return v
def ev(x,gradient=True,exponents=powers):
    cols=len(exponents); assert len(x)==cols
    assert all(v>0 for v in x) and sum(x)>A(1)/2
    linear,segments=panels(tuple(exponents))
    ys=[[A(0) for _ in range(9)] for _ in range(1+cols*int(gradient))]
    for a0,t,base,g,rem in segments:
        f=sumprod(g,x).rsqrt()
        w=f*a0
        v=integrate(base,w,None,ys[0])
        area=(w,w*base[4])
        out=[v]
        if gradient:
            fd=-w*f*f/2
            for j,h in enumerate(g):
                out.append(integrate(base,fd*h,area,ys[j+1],v))
        ys=[[P(item.coeffs())(t)+rem for item in row] for row in out]
    order=[0,4,8,1,2,3]
    values=[sumprod(row,x) for row in linear]+[ys[0][r] for r in order]
    jac=Mat(linear+[[row[r] for row in ys[1:]] for r in order]) if gradient else None
    return Mat([[u] for u in values]),jac
def arr(M):return [[float(v.mid()) for v in row] for row in M.tolist()]
def x0():return [A(1)/len(powers)]*len(powers)

directions=((10,0,0),(0,45,0),(0,0,150),(3500,-35375,-77624),(-3500,35375,77624))
def norm(Y):
    return max(sum(x.abs_upper() for x in row).upper() for row in Y.tolist())
def show(U,nd=23):return U.str(nd)
def center(U,nd=43):return U.mid().str(nd,radius=False)
def eye(n):return Mat([[int(i==j) for j in range(n)] for i in range(n)])
def target(base,dir):
    return Mat([[a[0]*(1+A(n)/10**9)] for a,n in zip(base.tolist(),(0,)*7+tuple(dir),strict=True)])
def step(X,dX):return [(x+y[0]).mid() for x,y in zip(X,dX.tolist(),strict=True)]
def discover():
    setup()
    v0,J0=ev(x0())
    ret=[]
    for d in directions:
        b=target(v0,d)
        x=step(x0(),J0.mid().solve((b-v0).mid()))
        residuals=[]
        for _ in range(10):
            fx,jx=ev(x)
            dx=jx.mid().solve((b-fx).mid())
            x=step(x,dx)
            maxstep=norm(dx)
            residuals.append(show(maxstep,5))
            if maxstep<A('1e-26'):break
        else:raise ArithmeticError(residuals)
        ret.append(dict(dir=d,center=list(map(center,x)),exploratory_max_corrections=residuals))
    return ret
def verify(entry,v0):
    d=entry['dir']
    b=target(v0,d)
    rad=A('1e-20')
    x=list(map(A,entry['center']))
    assert len(x)==len(powers)
    box=[A(t,rad) for t in x]
    v,j=ev(x)
    _,bound=ev(box)
    C=j.mid().inv().mid()
    radius0=norm(C*(v-b))
    factor=norm(eye(len(x))-C*bound)
    assert radius0+rad*factor<rad and factor<1
    assert max(abs(z) for z in d)>0
    return dict(change_units_1e9=d,center=entry["center"],r="1e-20",min_weight_lower=show(min(t.lower() for t in box),12),
                preconditioned_center_bound=show(radius0),contraction_bound=show(factor),
                image_bound=show(radius0+rad*factor),jacobian_det=show(bound.det()),
                targets=[show(t[0]) for t in b.tolist()])
def main():
    from pathlib import Path
    import sys
    path=Path(__file__).with_name('gas_centers.json')
    if '--locate' in sys.argv:
        print(json.dumps(discover(),indent=2))
        return
    setup()
    v,j=ev(x0())
    assert not j.det().contains(0)
    centers=json.loads(path.read_text())
    assert tuple(tuple(t['dir']) for t in centers)==directions
    checks=[verify(c,v) for c in centers]
    side=4
    V=v[5,0]*side**3
    assert v[4,0]<A(side)/2
    p_order=4*A.pi()*v[6,0]/(3*side**3*v[5,0]**2)
    print(json.dumps(dict(type="synthetic Einstein-Vlasov, equal-mass shells, no universe fit",
        bits=ctx.prec,order=ctx.cap,panels=40,momenta=["2^"+str(k) for k in powers],x0="1/10",
        scale_factor=["1/32","1"],side=side,volume=show(V),labelled_probability=show(p_order),
        lab=lab,base=[show(t[0]) for t in v.tolist()],base_det=show(j.det(),32),base_jac=[[center(v) for v in row] for row in j.tolist()],checks=checks),indent=2))
if __name__=='__main__':main()

