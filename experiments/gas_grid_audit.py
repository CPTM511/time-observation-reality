"""Independent numerical audit: standard-library decimals, physical p^2, double-exponential rule in a.
The compressed data are read in original file order, including the swapped last pair.
This script does not use Arb, Gauss nodes, the main data loader or the optimizer.
"""
from decimal import Decimal as D,localcontext
import json
from pathlib import Path
from functools import lru_cache
pdir=Path(__file__).resolve().parent
def read(f):return json.loads((pdir/f).read_text())
pi=D('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803483')
lams=['.01','.25','.5','.75','.95','.995','.99999']
def model(l,w,c):
    energy=[(1/t-1,D('.3')*v*t.sqrt()) for t,v in zip(map(D,l),map(D,w),strict=True)]
    return D(c),energy
def models():
    base=model(lams,['.005']*6+['.97'],'.7')
    alt=read('gas_grid_centers.json')['center']
    out=[base,model(alt[:6],alt[6:],'.7')]
    for t in read('gas_vacuum_centers.json'):
        b=t['center']
        loc=b[:5];loc.insert(0 if t['side']==0 else 5,lams[t['side']])
        out.append(model(loc,b[5:11],b[-1]))
    return out
def speed(a,m):
    c,w=m
    return (c*a**4+sum(x*(a*a+u).sqrt() for u,x in w)).sqrt()
@lru_cache(None)
def rule(N):
    out=[]
    for j in range(-5*N,5*N+1):
        y=(D(j)/N).exp();A=(y-1/y)*pi/4
        e=(2*A).exp()
        x=(e-1)/(e+1)
        w=(y+1/y)*pi*e/N/(1+e)**2
        out.append((x,w))
    return out
def evaluate(a,b,typ,N):
    vals=[D(0)]*4
    for x,w in rule(N):
        q=(a+b)/2+x*((b-a)/2)
        h=w*(b-a)/2/speed(q,typ)
        vals[0]+=h;vals[1]+=h*q;vals[2]+=h/q;vals[3]+=h/q**2
    return vals
def table():
    rows=[l.split() for l in (pdir/'bao_mean.txt').read_text().splitlines() if l and not l.startswith('#')]
    assert rows[0][2]=='DV_over_rs'
    data={(D(z),k):D(y) for z,y,k in rows[1:]}
    V=[list(map(D,r.split()[1:])) for r in (pdir/'bao_cov.txt').read_text().splitlines()[1:] if r.strip()]
    assert len(data)==len(V)==12 and all(len(r)==12 for r in V)
    assert all(V[i][j]==0 for i in range(12) for j in range(12) if i//2!=j//2)
    return data,V
def whiten(pred,data,V,S):
    err=[v-S*pred[k] for k,v in data.items()]
    val=D(0)
    for i in range(0,12,2):
        x,y=err[i:i+2]
        a,b,c=V[i][i],V[i][i+1],V[i+1][i+1]
        assert a>0 and a*c>b*b
        val+=(x*x*c-2*b*x*y+a*y*y)/(a*c-b*b)
    return val
def observables(data,model,N):
    p={};hist=[];u=D(1);m=D(0);y=[]
    for z in sorted(set(z for z,k in data)):
        a=1/(1+z)
        q=evaluate(a,u,model,N)
        p[(z,'DH_over_rs')]=a*a/speed(a,model)
        m+=q[0];p[(z,'DM_over_rs')]=m;u=a
        y.extend([m,a*a/speed(a,model)])
        hist.append(q[1:])
    return p,[sum(row[j] for row in hist[1:]) for j in range(3)],hist,y
def rel(a,b):return max(abs(x/y-1) for x,y in zip(a,b,strict=True))
def mid(t):return D(t.strip('[]').split(' ')[0])
def plain(x):return str(+x)
def main():
    data,V=table()
    r1=read('gas_grid.json');r2=read('gas_vacuum.json')
    T=models()
    H=[observables(data,m,32) for m in T]
    L=[observables(data,m,16) for m in T]
    S=D('29.7')
    scale=[D('29.50'),S,D('29.90')]
    discrepancy=max(rel(z[3],H[0][3]) for z in H[1:])
    rounding=max(max(rel(h[3],l[3]),rel(h[1],l[1])) for h,l in zip(H,L))
    assert rounding<D('1e-36') and discrepancy<D('1e-48'),(rounding,discrepancy)
    assert rel([v*S for v in H[0][3]],list(map(mid,r1['canonical_means'])))<D('1e-30')
    test=[]
    for i,j,doc,key in ((0,1,r1,'left_vs_right'),(3,2,r2,'relative')):
        ratios=[a/b-1 for a,b in zip(H[i][1],H[j][1])]
        err=rel(ratios,list(map(mid,doc['relative_main'])))
        for u,v,out in zip(H[i][2][::-1],H[j][2][::-1],doc[key]):
            err=max(err,rel([p/q-1 for p,q in zip(u,v)],list(map(mid,out))))
        assert err<D('1e-16'),err
        test.append(dict(pair=[i,j],ratios=list(map(plain,ratios)),max_relative_gap_vs_rounded_Arb=plain(err)))
    cases=[]
    for s in scale:
        z=whiten(H[0][0],data,V,s)
        assert z<D('21.026')
        cases.append(dict(S=str(s),chi2=str(z),T=str(H[0][1][0]*s)))
    print(json.dumps(dict(type="synthetic histories; real compressed measurements only in covariance metric",
        N=[16,32],digits=74,max_grid_residual=str(discrepancy),change_on_refinement=str(rounding),checks=test,scales=cases),indent=2))
if __name__=='__main__':
    with localcontext() as c:
        c.prec=74
        main()
