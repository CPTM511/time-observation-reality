"""Minimal symmetric experiment under multiple reports and a shared
fraction of arbitrary trials in each direction. Envelopes and trimming are
computed exactly with rational numbers. Information functions use floats."""
from fractions import Fraction as F
from collections import defaultdict
from math import log,atanh,inf
from itertools import combinations
Z=F(0);O=F(1)
def norm(X):
    x=[F(v)for v in X];t=sum(x)
    assert t>0 and min(x)>=0
    return tuple(v/t for v in x)
def simple(p,q):
    p,q=F(p),F(q)
    return [(norm([p,1-p]),norm([q,1-q]))]
def eval_pts(H,x):
    for (a,b),(c,d)in zip(H,H[1:]):
        if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
    raise ValueError('outside')
def compact(H):
    pts=[]
    for x,y in H:
        if pts and x==pts[-1][0]:
            assert y==pts[-1][1];continue
        while len(pts)>=2:
            (u,v),(r,s)=pts[-2:]
            if (s-v)*(x-r)!=(y-s)*(r-u):break
            pts.pop()
        pts.append((x,y))
    assert (pts[0][0],pts[-1])==(Z,(O,Z))
    return pts
def from_lines(L):
    # Upper hull of intercept-slope pairs, restricted to [0,1].
    lines=sorted(set(L)|{(Z,Z)},key=lambda v:(v[1],-v[0]))
    active=[]
    for a,b in lines:
        if active and b==active[-1][2]:continue
        while active:
            x,c,d=active[-1]
            p=(c-a)/(b-d)
            if p>x:break
            active.pop()
        active.append((p if active else Z,a,b))
    return compact([(x,a+b*x)for x,a,b in active if x<1]+[(O,Z)])
def sym(arms):
    L=[]
    for p,q in arms:
        assert sum(p)==sum(q)==O and len(p)==len(q) and min(p+q)>=0
        for u,v in [(p,q),(q,p)]:
            a=b=Z
            for y,w in sorted(zip(u,v),key=lambda x:(x[0]-x[1])/(x[0]+x[1])if sum(x)>0 else -1,reverse=True):
                if y<=w:break
                a+=y-w;b-=y+w
                L.append((a,b))
    return from_lines(L)
def combine(weights,curves):
    assert len(weights)==len(curves)
    T=sorted({t for H in curves for t,d in H})
    return compact([(t,sum(w*eval_pts(H,t)for w,H in zip(weights,curves)))for t in T])
def atoms(H,total=O):
    a=-total;P={}
    for (x,y),(u,v)in zip(H,H[1:]):
        b=(v-y)/(u-x)
        assert a<=b<=0,(H,a,b)
        if b>a:P[x]=b-a
        a=b
    if a<0:P[O]=-a
    assert sum(P.values())==total
    assert sum(k*v for k,v in P.items())==H[0][1]
    return P
def evaluate(P,x):
    return sum(w*max(Z,v-x)for v,w in P.items())
def singular(H):
    return H[-2][1]/(1-H[-2][0])
def gate(H,eps):
    # Cut point for subtracting eps*(1-t) and clipping at zero.
    if eps>=H[0][1]:return Z
    if eps<=singular(H):return O
    for (t,y),(u,v)in zip(H,H[1:]):
        a=y-eps*(1-t);b=v-eps*(1-u)
        if a>0 and b<=0:
            return t+(u-t)*a/(a-b)
    raise ArithmeticError()
def residual(H,eps):
    assert 0<=eps<=1
    t=gate(H,eps)
    return compact([(x,y-eps*(1-x))for x,y in H if x<t]+[(t,Z),(O,Z)])
def optimal(weights,curves,eps):
    assert sum(weights)==1 and 0<=eps<1
    H=combine(weights,curves)
    t=gate(H,eps)
    if t==0:
        d=H[0][1]
        amounts=[h[0][1]+(eps-d)*(1-h[0][1])/(1-d) for h in curves]
    elif t==1:
        s=singular(H)
        amounts=[eps*singular(h)/s if s else Z for h in curves]
    else:amounts=[eval_pts(h,t)/(1-t) for h in curves]
    assert sum(a*w for a,w in zip(amounts,weights))==eps
    assert all(0<=a<=1 for a in amounts)
    A=combine(weights,[residual(h,a)for h,a in zip(curves,amounts)])
    assert A==residual(H,eps)
    return A,t,amounts
def trim(p,q,eps):
    d=sum(max(Z,x-y)for x,y in zip(p,q))
    if eps>=d:
        z=tuple(min(x,y)*(1-eps)/(1-d) if d<1 else Z for x,y in zip(p,q))
        return z,z
    def one(p,q):
        # Subtract first any mass at infinite likelihood ratio.
        out=list(p);left=eps
        for i,z in enumerate(q):
            if z==0:
                sub=min(left,p[i]);left-=sub;out[i]-=sub
        if left==0:return tuple(out)
        J=sorted([i for i,z in enumerate(q)if 0<z<p[i]],key=lambda i:p[i]/q[i],reverse=True)
        sx=sy=Z
        for j,i in enumerate(J):
            sx+=p[i];sy+=q[i]
            bound=(sx-left)/sy
            if j+1==len(J)or bound>=p[J[j+1]]/q[J[j+1]]:break
        assert bound>=1
        return tuple(min(x,bound*y)for x,y in zip(p,q))
    a,b=one(p,q),one(q,p)
    assert sum(a)==sum(b)==1-eps
    return a,b
def trim_all(arms,eps):
    if eps==1:return []
    return [(norm(a),norm(b))for a,b in [trim(p,q,eps)for p,q in arms]]
def moments(A):
    # moments for unnormalised weights on the uncontaminated part.
    d=sum(x*v for x,v in A.items())
    j=k=0.
    for v,w in A.items():
        if not w:continue
        u=float(v);a=float(w)
        if v==1:
            j+=a;k=inf
        else:
            j+=a*((1+u)*log(1+u)+(1-u)*log(1-u))/(2*log(2))
            k+=a*2*u*atanh(u)
    return float(d),j,k
def signed(P):
    x=[];w=[]
    for v,p in P.items():
        if v==0:x.append(v);w.append(p)
        else:x.extend([-v,v]);w.extend([p/2,p/2])
    return x,w
