"""Companion to gas_grid: free nonnegative constant vacuum term, one fixed endpoint per representation.
Initial Gaussian--Radau nodes in transformed spectral moments, later solve the actual nonlinear problem.
"""
from flint import arb as R, arb_mat as Matrix, arb_poly as Poly
from pathlib import Path
import gas_grid as g
import json,sys
def unfold(x,side):
    n=g.J
    p=list(x[:n-1]);p.insert(0 if side==0 else n-1,g.support[side])
    return p,x[n-1:2*n-1],x[-1]
def check(x,side):
    p,v,c=unfold(x,side)
    assert side in (0,-1)
    g.check(p+v)
    assert c>0 and c<1 and p[0]>0 and p[-1]<1
    assert p[-1]<g.support[-1] if side==0 else p[0]>g.support[0]
def init(side,pivot='0.5',move=None):
    n=g.J
    t=R(pivot)**2
    r=g.support[side];q0=r/(1+(t-1)*r)
    if move is None:
        p=g.support;v=g.primary[n+1:];dp=dv=[R(0)]*(n+1)
        c=g.gamma
    else:
        X,dX=move
        p,v,c=unfold(X,side)
        dp,dv,dc=unfold(dX,side)
        dp[side]=R(0)
        c=(c+dc).mid()
    m=[R(0)]*(2*n-1)
    for a,w,da,dw in zip(p,v,dp,dv):
        k=(1+(t-1)*a).sqrt()
        u=a/k**2
        b=w*k;db=k*dw+w*(t-1)*da/(2*k)
        du=da/k**4
        for i in range(2*n-1):
            m[i]+=(b+db)*u**i+(i*b*du*u**(i-1) if i else 0)
    r_m=[v-q0*u for v,u in zip(m[1:],m[:-1])]
    f=Matrix([[r_m[i+j] for i in range(n-1)] for j in range(n-1)]).solve(Matrix([[-w] for w in r_m[n-1:]]))
    roots=Poly(g.line(f)+[1]).complex_roots(tol=1.e-62,maxprec=2048)
    assert all(z.imag.contains(0) for z in roots)
    q_int=sorted([z.real for z in roots])
    q=q_int.copy();q.insert(0 if side==0 else n-1,q0)
    w=Matrix([[a**i for a in q] for i in range(n)]).solve(Matrix([[v] for v in m[:n]]))
    a=[f/(1+(1-t)*f) for f in q]
    xis=[(b[0]/(1+(t-1)*u).sqrt()).mid() for u,b in zip(a,w.tolist())]
    del a[side]
    ret=[z.mid() for z in a]+xis+[c]
    check(ret,side)
    return ret
def ev(x,side,extra=False):
    check(x,side)
    p,v,c=unfold(x,side)
    def coeff(a):
        q=a*a-1
        k=[(1+q*s).sqrt() for s in p]
        E=c*a**4+g.omega*sum(y*z for y,z in zip(k,v))
        A=[g.omega*z*q/(2*y) for y,z in zip(k,v)]
        del A[side]
        return E,A+[g.omega*y for y in k]+[a**4]
    z=[];jac=[];other=[]
    for i,a in enumerate(g.grid[:-1]):
        v0,d0=coeff(a)
        z.append([v0]);jac.append(d0)
        pts,err=g.segment(i)
        vals=[R(0) for _ in range(4)]
        deriv=[R(0) for _ in range(2*g.J)]
        for v1,s in pts:
            y,d=coeff(v1)
            ell=s*y.rsqrt()
            vals[0]+=ell
            if extra:
                vals[1]+=ell*v1;vals[2]+=ell/v1;vals[3]+=ell/v1**2
            r=-ell/(2*y)
            deriv=[u+r*t for u,t in zip(deriv,d)]
        z.append([vals[0]+err]);jac.append([u+err for u in deriv]);other.append([u+err for u in vals[1:]])
    return Matrix(z),Matrix(jac),other
def find(side,pivot='0.5',echo=False):
    goal,_,_=g.ev(g.primary,False,False)
    x=init(side,pivot);history=[]
    if echo:print(side,'initial',[float(z) for z in x],file=sys.stderr)
    for i in range(40):
        F,D,_=ev(x,side)
        dx=D.mid().solve((goal-F).mid())
        s=R(1)
        while True:
            try:x_new=init(side,pivot,(x,[s*b for b in g.line(dx)]));break
            except (AssertionError,ValueError):
                s/=2
                assert s>R('1e-7')
        x=x_new
        history.append([i,float(g.norm(dx)),float(s),float(g.norm(F-goal))])
        if echo:print(history[-1],file=sys.stderr)
        if g.norm(dx)<R('1e-62'):break
    else:raise ArithmeticError(history[-2:])
    return dict(side=side,pivot=pivot,center=list(map(g.center,x)),steps=history)
def verify(entry):
    side=entry['side']
    goal,_,_=g.ev(g.primary,False,False)
    x=list(map(R,entry['center']))
    v,J0,_=ev(x,side)
    C=J0.mid().inv().mid()
    r=R('1e-45')
    box=[R(z,r) for z in x]
    _,D,U=ev(box,side,True)
    I=Matrix([[int(i==j) for j in range(2*g.J)] for i in range(2*g.J)])
    e=g.norm(C*(v-goal));k=g.norm(I-C*D)
    assert k<1 and e+k*r<r,(e,k,e+r*k,g.norm(C))
    p,w,c=unfold(box,side)
    H0=(c+g.omega*sum(w)).sqrt()
    assert c>0 and (c>g.gamma if side==0 else c<g.gamma)
    cert=dict(inverse_norm=g.norm(C).str(18),e=e.str(18),k=k.str(18),image=(e+k*r).str(18),box_radius=r.str(5))
    return U,dict(inputs=entry,certificate=cert,unknown_constant=c.str(32),gamma_delta=(c-g.gamma).str(21),
        relative_H0=(H0-1).str(21),result=[[z.str(32) for z in row] for row in U])
def report(centers):
    (m,a),(n,b)=list(map(verify,centers))
    assert a['inputs']['side']==0 and b['inputs']['side']==-1
    agg=lambda U:[g.ref*sum(z) for z in zip(*U[:-1])]
    def ratios(u,v):
        ret=[x/y-1 for x,y in zip(u,v)]
        assert ret[0]>0 and ret[1]<0 and ret[2]<0
        return [z.str(18) for z in ret]
    return dict(type='projected extrema when vacuum term also unknown. Synthetic profiles on measured grid',
        high_gamma_low_T=a,low_gamma_high_T=b,relative=[ratios(u,v) for u,v in zip(n,m)],
        relative_main=ratios(agg(n),agg(m)),long_T=[z.str(32) for z in agg(n)],short_T=[z.str(32) for z in agg(m)])
if __name__=='__main__':
    g.setup()
    if '--locate' in sys.argv:out=[find(i,echo=True) for i in (0,-1)]
    else:out=report(json.loads(Path(__file__).with_name('gas_vacuum_centers.json').read_text()))
    print(json.dumps(out,indent=2))
