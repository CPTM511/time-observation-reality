"""Verify curved projection with analytic Hessian control and 180-bit intervals."""
from bao_proof import A,at,J,mulsum,zero,arb,data,coverage,forward,backward,distance,ROOT,norm2
import json
def read(f):return json.loads((ROOT/f).read_text(),parse_float=str)
def mapgeo(y,k,radial):
    m=abs(k).sqrt();new=[]
    for j,x in enumerate(y):
        if j%2:new.append(x);continue
        z=m*x
        if k>0:
            assert z>0 and (z<1 if radial else z<arb.pi()/2)
            new.append((z.asin() if radial else z.sin())/m)
        else:new.append((z.asinh() if radial else z.sinh())/m)
    return new
def check(base,res):
    u,y,V=base
    k=A(res['k'])
    near=res['mode']=='near';a=A(-2);b=A(1)
    terms=[(at(l),at(r),int(i),A(c)) for l,r,i,c in res['terms']]
    x=[A(0) for _ in y];T=A(0)
    for w,seq in res['mixture']:
        w=A(w);assert w>0
        Y,t=forward(u,terms,seq,a,b)
        x=[v+w*i for v,i in zip(x,Y)]
        T+=w*t
    Y=mapgeo(x,k,False)
    d=distance(y,Y,V);R=d if near else A(res['R'])
    if not near:assert d<R and coverage(R,len(y))>A('.95')
    p=list(map(A,res['price']))
    lam=A(res['lam']);z=list(map(A,res['point']))
    high=[v+R*V[i][i].sqrt() for i,v in enumerate(y)]
    for i,h in enumerate(high):
        assert z[i]<=h and z[i]>=2*y[i]-h and 2*y[i]-h>0
    fmax=mapgeo(high,k,True)[0]/J(a,u[0])
    H=A(0);q=p.copy()
    for i in range(0,len(y),2):
        m=(1-k.max(A(0))*high[i]**2).sqrt()
        assert m>0
        H=H.max(zero(k*p[i])*high[i]*V[i][i]/m**3)
        q[i]=p[i]/(1-k*z[i]**2).sqrt()
    assert lam>H
    v=distance(y,z,V)
    correction=[m+lam*(a-b) for m,a,b in zip([mulsum(w,q) for w in V],y,z)]
    diff=distance(correction,[A(0)]*len(y),V)
    B=mulsum(p,mapgeo(z,k,True))+lam/2*(R**2-v**2)+diff**2/2/(lam-H)
    eps,adj,rem=backward(u,terms,p,res['control'],a,b)
    B+=eps*fmax
    inside=d if near else T
    outside=(d*d-2*B/lam).max(A(0)).sqrt() if near else B
    gap=inside-outside if near else outside-inside
    assert abs(inside-(-1 if near else 1)*A(res['inner']))<A('1e-9')
    assert gap>=0 and gap<A('1.e-5')
    return dict(mode=res['mode'],sign=res['sign'],inside=str(inside),outside=str(outside),gap=float(gap.upper()),hessian_ratio=float(H/lam))
def main():
    base=data(read('bao_bounds_cert.json')['dec'])
    big=read('bao_curvature_cert.json')
    print(json.dumps({n:[check(base,r) for r in reports] for n,reports in big.items()},indent=2))
if __name__=='__main__':main()
