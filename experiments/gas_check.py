"""Independent, standard-library, high precision test. No Arb or Taylor series.
Integrate powers of eta and use the binomial expansion of (eta - eta')^3.
All models are synthetic. Numerical checks are not interval enclosures.
"""
from decimal import Decimal as D, localcontext
from pathlib import Path
from functools import lru_cache
import math,json

def legendre(x,n):
    p=[D(1),x]
    for j in range(1,n+1):p.append(((2*j+1)*x*p[-1]-j*p[-2])/(j+1))
    return p
def rule(n):
    roots=[]; weights=[]
    for j in range(1,n+1):
        x=D(str(-math.cos((j-.25)*math.pi/(n+.5))))
        for _ in range(9):
            ps=legendre(x,n)
            slope=n*(ps[n-1]-x*ps[n])/(1-x*x)
            x-=ps[n]/slope
        ps=legendre(x,n)
        assert abs(ps[n])<D("1e-50")
        roots.append(ps)
        weights.append(2*(1-x*x)/(n*(ps[n-1]-x*ps[n]))**2)
    assert abs(sum(weights)-2)<D("1e-50")
    def primitive(at,p):
        return at[1]+1+sum(p[k]*(at[k+1]-at[k-1]) for k in range(1,n))
    cumulative=[[w*primitive(at,p)/2 for w,p in zip(weights,roots)] for at in roots]
    return [p[1] for p in roots],weights,cumulative
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
@lru_cache(None)
def grid(order):
    x,w,C=rule(order)
    p=[D(1)/256,D(1)/64,D(1)/32,D(1)/16,D(1)/8,D(1)/4,D(1)/2,D(1),D(2),D(8)]
    def basis(a):return [(z*z+a*a).sqrt() for z in p]
    panels=[]
    for i in range(5):
        l=D(2)**(i-5)
        ab=[l*(3+v)/2 for v in x]
        panels.append((l/2,ab,[basis(u) for u in ab]))
    return p,panels,w,C,basis(D(1)/32),basis(D(1))
def eval_all(x,n=32):
    p,panels,w,C,g,h=grid(n)
    m=[a/b for a,b in zip(x,h,strict=True)]
    out=[sum(m),dot(p,m),dot(g,m),dot(h,m)]
    M=T=L1=L2=J=D(0)
    W=[D(0)]*4
    for half,ab,A in panels:
        v=[half/dot(m,k).sqrt() for k in A]
        eta=[M+dot(row,v) for row in C]
        M+=dot(w,v)
        T+=dot([z*t for z,t in zip(v,ab)],w)
        L1+=dot([z/t for z,t in zip(v,ab)],w)
        L2+=dot([z/t**2 for z,t in zip(v,ab)],w)
        f=[z*t**4 for z,t in zip(v,ab)]
        V=[]
        for k in range(4):
            V.append([W[k]+dot(row,f) for row in C])
            W[k]+=dot(w,f)
            f=[z*t for z,t in zip(f,eta)]
        g3=[b**3*y0-3*b**2*y1+3*b*y2-y3 for b,y0,y1,y2,y3 in zip(eta,*V)]
        J+=dot(w,[e*a**4*t for e,a,t in zip(v,ab,g3)])
    return out+[M,W[0],J,T,L1,L2]
def det(m):
    n=len(m);b=[v[:] for v in m];ans=D(1)
    for k in range(n):
        r=max(range(k,n),key=lambda j:abs(b[j][k]))
        if r!=k:
            b[k],b[r]=b[r],b[k];ans=-ans
        ans*=b[k][k]
        for j in range(k+1,n):
            t=b[j][k]/b[k][k]
            b[j]=[z-t*h for z,h in zip(b[j],b[k])]
    return ans
def finite(X,h,order):
    columns=[]
    for p in range(10):
        plus=X[:];minus=X[:];plus[p]+=h;minus[p]-=h
        columns.append([(a-b)/(2*h) for a,b in zip(eval_all(plus,order),eval_all(minus,order))])
    return det(columns),list(map(list,zip(*columns)))
def main():
    models=json.loads(Path(__file__).with_name('gas_centers.json').read_text())
    with localcontext() as c:
        c.prec=62
        x=[D('0.1')]*10
        base=eval_all(x)
        result={'type':'numerical standard-library audit on simulated inputs','base':[str(q) for q in base]}
        delta=[]
        assert [e['dir'] for e in models]==[[10,0,0],[0,45,0],[0,0,150],[3500,-35375,-77624],[-3500,35375,77624]]
        for e in models:
            at=list(map(D,e['center']))
            low=eval_all(at,24);high=eval_all(at,32)
            diff=[a/b-1 for a,b in zip(high,base)]
            refin=max(abs(a/b-1) for a,b in zip(low,high))
            err=max(abs(a-D(t)*D('1e-9')) for a,t in zip(diff,[0]*7+e['dir']))
            assert err<D('1e-24') and refin<D('1e-23'),(err,refin)
            delta.append(dict(error=str(err),quad_change=str(refin),changes=[str(v) for v in diff]))
        result["checks"]=delta
        d1,J1=finite(x,D("1e-10"),24)
        d2,J2=finite(x,D("1e-16"),32)
        assert abs(d1/d2-1)<D('1e-14')
        assert abs(d2/D("1.437831255397675621764074e-26")-1)<D('1e-20')
        path=Path(__file__).with_name("gas_exact.json")
        if path.exists():
            proof=json.loads(path.read_text())
            discrepancies=[abs(v/D(t)-1) for col,refs in zip(J2,proof['base_jac'],strict=True) for v,t in zip(col,refs,strict=True)]
            assert len(discrepancies)==100 and max(discrepancies)<D('1e-23')
            result['base_jac_max_relative_error']=str(max(discrepancies))
        result["derivative_dets"]=[str(d1),str(d2)]
        result["self_consistency"]=str(abs(d1/d2-1))
        print(json.dumps(result,indent=2))
if __name__=="__main__":main()
