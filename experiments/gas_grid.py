"""An exactly matched synthetic pair on the redshift grid of the six anisotropic measurements.
Not an inference of physical particles. Arb encloses Gauss--Legendre values and quadrature errors.
Run --locate to repeat the search, then without options to validate the supplied centers.
"""
from pathlib import Path
from flint import arb as R, arb_mat as Matrix, arb_poly as Poly, ctx
from functools import lru_cache
from fractions import Fraction as Q
import json,sys
from gas_analytic import get_nodes
def rq(x):return R(x.numerator)/x.denominator
def setup(bits=384,n=88):
    global scales,grid,J,omega,ref,support,gamma,primary,order,gk,gw
    ctx.prec=bits;order=n
    scales=get_nodes();grid=list(map(rq,scales))
    J=len(grid)-1
    omega=R(3)/10;gamma=1-omega;ref=R(297)/10
    support=list(map(R,['0.01','0.25','0.50','0.75','0.95','0.995','0.99999']))
    primary=support+[R(1)/200]*6+[R(97)/100]
    gk,gw=zip(*(R.legendre_p_root(n,i,weight=True) for i in range(n)))
    assert min(gw)>0 and sum(gw).contains(2)
    segment.cache_clear()
def coeff(a,x,diff=False):
    n=len(x)//2; q=a*a-1
    k=[(1+q*s).sqrt() for s in x[:n]]
    E=gamma*a**4+omega*sum(c*b for c,b in zip(k,x[n:]))
    if not diff:return E
    return E,[omega*z*q/(2*y) for y,z in zip(k,x[n:])]+[omega*y for y in k]
def check(x,interior=False):
    n=len(x)//2
    assert n*2==len(x)
    assert min(x)>0 and x[n-1]<1 and all(u<v for u,v in zip(x[:n-1],x[1:n]))
    assert sum(x[n:])>R('.8') and sum(x[n:])<R('1.2')
    if interior:assert x[0]>support[0] and x[n-1]<support[-1]
def quadpoints(l,r):
    assert l>R('.3') and r>l and r<R('1.00001')
    m=(r+l)/2;h=(r-l)/2
    ratio=4*h/m
    assert ratio<R('.55')
    # Taylor at m, radius m/4, exact through degree 2n-1. Both integral and rule tail.
    err=R(0,10**6*(r-l)*ratio**(2*order))
    return [(m+h*x,h*y) for x,y in zip(gk,gw)],err
def paneldata(l,r):
    splits=1
    while 4*(r-l)/(splits*l*2)>R('0.25'):splits+=1
    pts=[];errors=R(0)
    for i in range(splits):
        x,y=quadpoints(l+(r-l)*i/splits,l+(r-l)*(i+1)/splits)
        pts+=x;errors+=y
    return pts,errors
@lru_cache(None)
def segment(j):return paneldata(grid[j],grid[j+1])
def integrals(x,g,grad=True,extra=False):
    # values: conformal length and optionally proper time, propagation weights 1 and 2.
    pts,errors=g
    result=[R(0)]*(4 if extra else 1)
    deriv=[R(0)]*len(x)
    for a,c in pts:
        if grad:
            E,d=coeff(a,x,True)
            ell=c*E.rsqrt()
            v=-ell/(2*E)
            deriv=[u+v*w for u,w in zip(deriv,d)]
        else:ell=c*coeff(a,x).rsqrt()
        result[0]+=ell
        if extra:
            result[1]+=ell*a
            result[2]+=ell/a
            result[3]+=ell/(a*a)
    return [v+errors for v in result],[v+errors for v in deriv]
def ev(x,extra=False,grad=True):
    check(x)
    z=[];d=[];other=[]
    for i,a in enumerate(grid[:-1]):
        if grad:
            v,w=coeff(a,x,True)
            d.append(w)
        else:v=coeff(a,x)
        z.append([v])
        u,w=integrals(x,segment(i),grad,extra=extra)
        z.append([u[0]])
        if grad:d.append(w)
        other.append(u[1:])
    return Matrix(z),Matrix(d) if grad else None,other
def norm(A):
    return max(sum(v.abs_upper() for v in row).upper() for row in A.tolist())
def init(pivot='0.5',move=None):
    # Match first 12 Taylor coefficients of the gas at t=pivot^2 by Gaussian quadrature in q.
    t=R(pivot)**2
    p=primary[:J+1];x=primary[J+1:]
    k=[(1+(t-1)*s).sqrt() for s in p]
    q=[s/y**2 for s,y in zip(p,k)]
    m=[sum(y*v*w**i for y,v,w in zip(k,x,q)) for i in range(2*J)]
    if move is not None:
        X,dX=move
        p=X[:J];x=X[J:];dp=dX[:J];dx=dX[J:]
        m=[R(0)]*(2*J)
        for a,v,da,dv in zip(p,x,dp,dx):
            k=(1+(t-1)*a).sqrt()
            u=a/(k*k)
            b=v*k
            db=k*dv+v*(t-1)*da/(2*k)
            du=da/(k**4)
            for i in range(2*J):
                m[i]+=(b+db)*u**i+(i*b*du*u**(i-1) if i else 0)
    c=Matrix([[m[i+j] for i in range(J)] for j in range(J)]).solve(Matrix([[-w] for w in m[J:]]))
    roots=Poly([u[0] for u in c.tolist()]+[1]).complex_roots(tol=1e-60,maxprec=2048)
    assert all(z.imag.contains(0) for z in roots)
    v=sorted([z.real for z in roots])
    y=Matrix([[a**i for a in v] for i in range(J)]).solve(Matrix([[w] for w in m[:J]]))
    a=[f/(1+(1-t)*f) for f in v]
    return [z.mid() for z in a]+[(b[0]/(1+(t-1)*u).sqrt()).mid() for u,b in zip(a,y.tolist())]
def center(z,nd=83):return z.mid().str(nd,radius=False)
def line(A):return [a[0] for a in A.tolist()]
def find(pivot='0.5',echo=False):
    goal,_,_=ev(primary,False,False)
    x=init(pivot);history=[]
    if echo:print('initial',[float(z) for z in x],file=sys.stderr)
    for i in range(40):
        F,D,_=ev(x)
        dx=D.mid().solve((goal-F).mid())
        s=R(1)
        while True:
            x_new=init(pivot,(x,[s*b for b in line(dx)]))
            try:check(x_new,True);break
            except AssertionError:
                s/=2
                assert s>R('1e-7')
        x=x_new
        history.append([i,float(norm(dx)),float(s),float(norm(F-goal))])
        if echo:print(history[-1],file=sys.stderr)
        if norm(dx)<R('1e-62'):break
    else:raise ArithmeticError(history[-2:])
    return dict(pivot=pivot,center=list(map(center,x)),steps=history)
def verify(entry):
    goal,_,left=ev(primary,True,False)
    x=list(map(R,entry['center']))
    v,J0,_=ev(x)
    C=J0.mid().inv().mid()
    r=R('1e-45')
    box=[R(z,r) for z in x]
    check(box,True)
    _,D,right=ev(box,True)
    I=Matrix([[int(i==j) for j in range(2*J)] for i in range(2*J)])
    e=norm(C*(v-goal));k=norm(I-C*D)
    assert k<1 and e+k*r<r,(e,k,e+r*k,norm(C))
    def compare(p,q):
        ret=[u/v-1 for u,v in zip(p,q)]
        assert ret[0]>0 and ret[1]<0 and ret[2]<0
        return [z.str(18) for z in ret]
    rel=[compare(p,q) for p,q in zip(left,right)]
    agg=lambda a:[sum(z) for z in zip(*a[:-1])]
    measures=[]
    for i,a in enumerate(grid[:-1]):
        measures.extend([sum(goal[2*j+1,0] for j in range(i,J))*ref,ref*a*a*goal[2*i,0].rsqrt()])
    hratio=(coeff(R(1),box)/coeff(R(1),primary)).sqrt()
    return dict(type="exact synthetic matches on actual grid, geometric background only",
       inputs=entry,bits=ctx.prec,order=order,scale=ref.str(9),heights=[u.str(32) for u in line(goal)],
       canonical_means=[z.str(32) for i in range(J-1,-1,-1) for z in measures[2*i:2*i+2]],
       left=[[z.str(29) for z in row] for row in left],right=[[z.str(29) for z in row] for row in right],
       left_total=[(z*ref).str(30) for z in agg(left)],right_total=[(z*ref).str(30) for z in agg(right)],
       left_vs_right=rel,relative_main=compare(agg(left),agg(right)),relative_H0_right=(hratio-1).str(22),
       certificate=dict(inverse_norm=norm(C).str(18),e=e.str(18),k=k.str(18),image=(e+k*r).str(18),box_radius=r.str(5)))
if __name__=='__main__':
    setup()
    if '--locate' in sys.argv:out=find(echo=True)
    else:out=verify(json.loads(Path(__file__).with_name('gas_grid_centers.json').read_text()))
    print(json.dumps(out,indent=2))
