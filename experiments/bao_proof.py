"""Independent interval verification of certificates. Does not import any optimizer.
All decimal strings in the data and witness schedules specify their exact written values.
Python-flint 180-bit balls. Snap a switching time within 2e-14 of a named node to it.
The dual checking control is only a suggestion; even incorrect signs incur a rigorous penalty.
"""
from pathlib import Path
from flint import arb,ctx
from math import factorial
import csv,json,sys
from functools import lru_cache
ctx.prec=180
ROOT=Path(__file__).resolve().parent
def A(x):return x if isinstance(x,arb) else arb(str(x))
def J(k,h):return (k*h).expm1()/k if k!=0 else h
def at(z):return A(z).log1p()
def one(a,b):return (a-b).contains(0)
def zero(x):return x.max(arb(0)).upper()
def include(lo,k,hi):
    if one(lo,k) or one(k,hi):return True
    assert (k<lo or k>lo) and (k<hi or k>hi)
    return lo<k<hi
def mulsum(a,b):return sum((s*t for s,t in zip(a,b)),arb(0))
def norm2(y,V):return mulsum(y,[mulsum(w,y) for w in V])
def distance(x,y,V):
    z=[a-b for a,b in zip(x,y)]
    val=arb(0)
    for j in range(0,len(z),2):
        a,b,c=V[j][j],V[j][j+1],V[j+1][j+1];D=a*c-b*b
        assert D>0 and a>0
        u,v=z[j:j+2]
        val+=(c*u*u-2*b*u*v+a*v*v)/D
    return val.sqrt()
def data(table,rounded=False):
    m=len(table['mean']);V=[[arb(0) for i in range(m)] for j in range(m)]
    z=table['z'];y=[]
    if rounded:
        with (ROOT/'bao_table4.csv').open() as f:
            pts=list(csv.DictReader(u for u in f if not u.startswith('#')))[1:len(z)+1]
        for j,w in enumerate(pts):
            assert float(w['z'])==float(z[j])
            h=2*j;y.extend([A(w['DM']),A(w['DH'])])
            a,b,c=A(w['sdDM']),A(w['sdDH']),A(w['rMH'])
            V[h][h],V[h+1][h+1],V[h][h+1],V[h+1][h]=a*a,b*b,a*b*c,a*b*c
    else:
        X=[r.split() for r in (ROOT/'bao_mean.txt').read_text().splitlines() if r.strip() and r[0]!='#']
        C=[r.split() for r in (ROOT/'bao_cov.txt').read_text().splitlines() if r.strip() and r[0]!='#']
        M=[(float(r[0]),r[2]) for r in X]
        ii=[M.index((float(k),t+'_over_rs')) for k in z for t in ('DM','DH')]
        y=[A(X[h][1]) for h in ii]
        V=[[A(C[i][j]) for j in ii] for i in ii]
    for i in range(m):
        assert abs(y[i]-A(table['mean'][i]))<A('1e-12')
        for j in range(m):
            if i//2!=j//2:assert V[i][j]==0
            assert one(V[i][j],V[j][i]) and abs(V[i][j]-A(table['cov'][i][j]))<A('1e-12')
    return [at(w) for w in z],y,V
def combine(us,ts,seq,a,b):
    # attach the exact ending coordinate to each interval
    ks=[arb(0),*us]+[v for t in ts for v in t[:2]]
    pts={float(v):v for v in ks};ends=[]
    for w,s in seq:
        t=A(w) if w is not None else us[-1]
        for k in ks:
            if abs(t-k)<A('2e-14'):t=k;break
        s=A(s)
        assert (one(s,a) or s>a) and (one(s,b) or s<b)
        assert t>=0 and (t<us[-1] or one(t,us[-1]))
        ends.append((t,s));pts[float(t)]=t
    knots=[pts[k] for k in sorted(pts)]
    assert all(any(one(w,v) for v in knots) for w in ks+[e[0] for e in ends])
    assert all(one(x[0],y[0]) or x[0]<y[0] for x,y in zip(ends,ends[1:]))
    pieces=[]
    for l,r in zip(knots[:-1],knots[1:]):
        assert r>l
        s=next(v for z,v in ends if one(z,r) or z>r)
        extra=[(k,c) for q,t,k,c in ts if include(q,(l+r)/2,t)]
        pieces.append((l,r,s,extra))
    return pieces
def forward(u,ts,seq,a,b):
    y=[];f=arb(1);m=arb(0);t=arb(0)
    for l,r,s,extra in combine(u,ts,seq,a,b):
        h=r-l;m+=f*J(s,h)
        for j,c in extra:t+=f*c*(j*l).exp()*J(s+j,h)
        f*=(s*h).exp()
        if any(one(v,r) for v in u):y.extend([m,f/ r.exp()])
    assert len(y)==2*len(u)
    return y,t
def reverse(l,r,s,w,right):
    h=r-l
    return (s*h).exp()*right+sum((x*(k*l).exp()*J(s+k,h) for k,x in w),arb(0))
def penalty(l,r,s,w,left,right,a,b):
    # K has the endpoint signs of the adjoint scaled by exp(s(u-l)).
    # When W has fixed sign this scaled quantity is monotone.
    h=r-l;e=(abs(s)*h).exp()
    sign=1 if one(s,a) else -1
    assert one(s,a) or one(s,b)
    bad=(sign*left).max(sign*right*(s*h).exp())
    interval=l.union(r)
    W=sum((v*(j*interval).exp() for j,v in w),arb(0))
    if not(W>=0 or W<=0):
        rest=h*e*abs(W).upper()
        if bad+rest>0 and rest>A('1e-15') and h>A('1e-12'):
            z=(l+r)/2
            v=reverse(z,r,s,w,right)
            return penalty(l,z,s,w,left,v,a,b)+penalty(z,r,s,w,v,right,a,b)
        bad+=rest
    return h*(b-a)*e*(b*l).max(b*r).exp()*zero(bad)
def backward(u,terms,p,control,a,b):
    K=arb(0);rem=arb(0)
    for l,r,s,extra in reversed(combine(u,terms,control,a,b)):
        c=arb(0)
        for i,z in enumerate(u):
            if one(r,z):K-=p[2*i+1]/z.exp()
            if one(r,z) or r<z:c-=p[2*i]
        w=extra+[(0,c)]
        left=reverse(l,r,s,w,K)
        rem+=penalty(l,r,s,w,left,K,a,b)
        K=left
    return zero(K+rem),K,rem
def coverage(R,n):
    x=R*R/2
    return 1-(-x).exp()*sum(x**k/factorial(k) for k in range(n//2))
def check(base,res):
    u,y,V=base
    a,b=map(A,res['slopes'])
    ts=[(at(l),at(r),int(k),A(c)) for l,r,k,c in res['terms']]
    Y=[arb(0) for _ in y];reward=arb(0)
    for w,control in res['mixture']:
        w=A(w);assert w>0
        G,F=forward(u,ts,control,a,b)
        reward+=w*F;Y=[z+w*x for z,x in zip(Y,G)]
    delta=A(res.get('bias',0));exact=False
    if delta:
        assert 0<delta<1
        fac=list(map(A,res['factor']));assert len(fac)==len(Y)
        assert max(abs(t-1) for t in fac)<delta
        if res['kind']=='closest' and all(abs(x/v-1)<delta for x,v in zip(y,Y)):
            Y=y;exact=True
        else:Y=[x*v for x,v in zip(Y,fac)]
    d=A(0) if exact else distance(Y,y,V)
    assert abs(d-A(res['dist']))<A('2e-9')
    p=list(map(A,res['price']))
    B,adj,err=backward(u,ts,[x-delta*abs(x) for x in p],res['control'],a,b)
    n=norm2(p,V).sqrt()
    nearest=res['kind']=='closest'
    R=d if nearest else A(res['radius'])
    if not nearest:
        assert R>d
        if R>4:assert coverage(R,len(y))>A('0.95')
    fmax=(y[0]+R*V[0][0].sqrt())/J(a,u[0])/(1-delta)
    if nearest:
        if exact:return dict(inside="0",outside="0",width_upper=0,verified_strict_box=True)
        assert n>0
        inner=d
        bound=(-mulsum(y,p)-B*fmax)/n
        gap=inner-bound
    else:
        inner=reward
        bound=mulsum(y,p)+R*n+B*fmax
        gap=bound-inner
    assert abs(inner-A(res['inner']))<A('5e-9')
    assert gap>A('-1e-18')
    out=dict(inside=str(inner),outside=str(bound),width_upper=float(gap.upper()),
         extra_for_wrong_signs=float((err*fmax).upper()),proposed_switch_start=float(adj),distance=float(d))
    if 'fraction_meta' in res:
        (l,r,k,sgn),(l2,r2,k2,coef)=ts
        assert abs(sgn)==1 and one(l,l2) and one(r,r2) and k2==0
        target=-sgn*coef
        denom=A(0)
        for w,c in res['mixture']:
            denom+=A(w)*forward(u,[(l,r,0,A(1))],c,a,b)[1]
        low=(y[0]-R*V[0][0].sqrt())/J(b,u[0])*(a*l).exp()*J(a,r-l)
        assert denom>=low and low>0
        ratio=target+sgn*inner/denom
        endpoint=target+sgn*zero(bound)/low
        assert abs(ratio-A(res['fraction_meta'][2]))<A('1e-8')
        width=sgn*(endpoint-ratio)
        assert width>=0
        out.update(ratio_inner=str(ratio),ratio_outer=str(endpoint),ratio_width=float(width.upper()))
    return out
def cases(data_file):
    raw=json.loads((ROOT/data_file).read_text(),parse_float=str)
    out={}
    for key,report in raw.items():
        base=data(report,key.startswith('rounded'))
        current={}
        for name,v in report.items():
            q=v if isinstance(v,list) else [v]
            if q and isinstance(q[0],dict) and 'mixture' in q[0]:
                current[name]=[check(base,x) for x in q]
        out[key]=current
    return out
if __name__=='__main__':
    out=cases(sys.argv[1] if len(sys.argv)>1 else 'bao_bounds_cert.json')
    print(json.dumps(out,indent=2))
