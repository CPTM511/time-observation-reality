"""Certified outer/inner proof for the two-parameter flat dust + Lambda comparison.
No scalar optimizer. Check two feasible models and exclude all other candidates outside a bracket.
"""
from bao_proof import *
from functools import lru_cache
def load(f):return json.loads((ROOT/f).read_text(),parse_float=str)
base=load('bao_bounds_cert.json')['dec']
u,y,V=data(base);z=[A(x) for x in base['z']]
R=A(base['R'])
def white(x):
    out=[]
    for j in range(0,len(y),2):
        a,b,c=V[j][j],V[j+1][j],V[j+1][j+1]
        out.extend([x[j]/a.sqrt(),(x[j+1]-b/a*x[j])/(c-b**2/a).sqrt()])
    return out
B=white(y)
def grid():
    n=32
    rule=[arb.legendre_p_root(n,j,weight=True) for j in range(n)]
    for a,b in zip([A(0),*z],z):
        d=1
        while 2*(b-a)/(1+a)/d>A('.34'):d+=1
        err=A(0);pts=[]
        for i in range(d):
            m=1+a+(2*i+1)*(b-a)/(2*d);h=(b-a)/(2*d)
            t=4*h/m
            assert t<A('.34')
            err+=arb(0,10**9*2*h*t**(2*n))
            for node,w in rule:
                v=m+h*node
                pts.append((v**3-1,w*h,w*h/v))
        yield pts,err,(1+b)**3-1
blocks=list(grid())
def model(m):
    G=[];F=A(0);T=A(0)
    for i,(pts,err,x0) in enumerate(blocks):
        for x,w,d in pts:
            v=(1+m*x).rsqrt()
            F+=w*v
            if i:T+=d*v
        F+=err
        if i:T+=err
        G.extend([F,(1+m*x0).rsqrt()])
    return white(G),T
def center(m,r):
    # x>=0. Absolute second derivative maximized at the lower parameter endpoint.
    G=[];T=[A(0)]*3;F=[A(0)]*3
    def vec(x):
        d=1+m*x;v=d.rsqrt()
        return [v,-v*x/(2*d),A('.75')*x*x*(d-r*x)**(-2)*(d-r*x).rsqrt()]
    for i,(pts,err,x0) in enumerate(blocks):
        for x,w,d in pts:
            a=vec(x)
            for j in range(3):
                F[j]+=w*a[j]
                if i:T[j]+=d*a[j]
        F=[t+err for t in F]
        if i:T=[t+err for t in T]
        G.extend([F.copy(),vec(x0)])
    a,b,c=[white(list(v)) for v in zip(*G)]
    assert min(c)>0
    # Line enclosure s(t) = a + t D, |t|<=r with D in b +/- r*c/2
    slopes=[v+arb(0,r*w/2) for v,w in zip(b,c)]
    td=T[1]+arb(0,r*T[2]/2)
    return a,slopes,T[0],td
def plane(m,r,targets):
    a,d,t,e=center(m,r)
    h=arb(0,r)
    # Three-term interval expansion of inner products
    def pair(x,y,v,w):
        return mulsum(x,v)+h*(mulsum(y,v)+mulsum(x,w)+h*mulsum(y,w))
    C=mulsum(B,B)-R*R
    # det([g',B'])-R^2||g'||^2 via the difference of slopes and values
    # with first and second orders aligned to preserve cancellation.
    g0=mulsum(a,B);g1=mulsum(d,B)
    q0=mulsum(a,a);q1=2*mulsum(a,d);q2=mulsum(d,d)
    det=C*q0-g0*g0+h*(C*q1-2*g0*g1+h*(C*q2-g1*g1))
    if det>0:return True
    for target,sign in zip(targets,[-1,1]):
        loc=sign*(target*(q0+h*(q1+h*q2))-(t+h*e)*(g0+h*g1))
        if not loc>0:return False
        v=[target*x-t*y for x,y in zip(a,B)]
        w=[target*x-e*y for x,y in zip(d,B)]
        test=pair(v,w,v,w)-(R*(t+h*e))**2
        if not test>0:return False
    return True
def main():
    # Values chosen using bao_flat.py. Exact decimal proposals. Shift normalizations
    # toward the fitter scale to provide a small interior margin.
    tests=[('0.32000765122','29.85608600'),('0.27261905324','29.08708635')]
    inside=[]
    for m,c in tests:
        a,t=model(A(m));s=A(c)
        v=[s*x-u for x,u in zip(a,B)]
        assert mulsum(v,v)<R*R
        inside.append(t*s)
    targets=[A('11.6763958'),A('12.0162273')]
    for m0,s0 in tests:
        m=A(m0)
        a,d,t,e=center(m,A(0))
        g,w=model(m)
        assert all(one(x,y) for x,y in zip(a,g)) and one(t,w)
        assert not plane(m,A('1e-8'),[A('11.68'),A('12.01')])
    pending=[(A('.5'),A('.5'),1)];used=0;deep=0
    while pending:
        m,r,j=pending.pop();used+=1;deep=max(j,deep)
        if plane(m,r,targets):continue
        assert j<34 and used<20000
        pending.extend([(m+r/2,r/2,j+1),(m-r/2,r/2,j+1)])
    print(json.dumps(dict(proposals=tests,inners=list(map(str,inside)),outers=list(map(str,targets)),
        boxes=used,depth=deep),indent=2))
if __name__=='__main__':main()
