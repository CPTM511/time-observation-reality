"""Finite clock deletion and stability in a synthetic 66-event example.
All interval tests use rational endpoints with outward rounding for square roots.
No optimization is needed. No experimental data.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import json
from vacuum_audit import read,signbox
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.l,self.h=a.l,a.h
        else:self.l,self.h=Q(a),Q(a if b is None else b)
        assert self.l<=self.h
    def __neg__(self):return I(-self.h,-self.l)
    def __add__(self,x):
        v=I(x)
        return I(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __sub__(self,x):return self+-I(x)
    def __rsub__(self,x):return x+-self
    def __mul__(self,x):
        v=I(x)
        p=[a*b for a in (self.l,self.h) for b in (v.l,v.h)]
        return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,x):
        v=I(x);assert v.l>0
        return self*I(1/v.h,1/v.l)
    def __rtruediv__(self,x):return I(x)/self
    def sqrt(self):
        n=10**36
        def lower(u):
            assert u>=0
            return isqrt((u.numerator*n*n)//u.denominator)
        return I(Q(lower(self.l),n),Q(lower(self.h)+1,n))
    def value(self):
        assert self.h-self.l<10**(-20)
        return float((self.l+self.h)/2)
    def strict(self):return self.l>0
    def bounds(self,n=22):
        c=10**n
        a=int(self.l*c//1);b=int(-((-self.h*c)//1))
        return [str(a)+'e-'+str(n),str(b)+'e-'+str(n)]
def sq(u):return u*u
A='A3';D='S235'
order=['ab','bc','cd','ac','bd','ad']
B=[10720100,-2884059,-7996468,9272219]
C=[10741800,-2882681,-7998338,9271966]
def wave():
    w,n,flat=read();assert n==10000
    w={k:[x*1000 for x in v] for k,v in w.items()}
    w.update(B=B,C=C);n=10**7
    rels=[]
    for i,j in combinations(w,2):
        x,y=w[i],w[j]
        if x[0]>y[0]:i,j,x,y=j,i,y,x
        h= i[0]=='A' and j[0]=='S' and i[1] in j[1:]
        h=h or (i,j) in [(A,'B'),(A,'C'),('B','C'),('B',D),('C',D)]
        # ±1/10^8 in each coordinate
        p=[u*10 for u in x];q=[u*10 for u in y]
        l,r=signbox(p,q,n*10,1)
        if h:
            assert l>0 and q[0]>p[0]+2,(i,j)
            rels.append([i,j])
        else:assert r<0,(i,j)
    assert len(rels)==191
    m=dict(a=A,b='B',c='C',d=D)
    def time(i,j):
        p,q=w[m[i]],w[m[j]]
        u,t=Q(p[0],n),Q(q[0],n)
        du,dv,x,y=[Q(v-z,n) for v,z in zip(q,p)]
        return ((t**5-u**5)/5)*(dv-sq(x)/du-sq(y)/(t**7-u**7))
    ts={ij:time(*ij) for ij in order}
    return flat,ts,rels
def norm(y):
    t,*v=y;return t*t-sum(sq(x) for x in v)
def diff(u,v):return [a-b for a,b in zip(u,v)]
def corner(Y):
    a=Y[A];d=Y[D]
    # A rational point on both null cones
    E=[Q(183,22),-Q(21885,1540),Q(3615,1540),Q(28995,1540),Q(3615,1540)]
    assert norm(diff(d,a))==441
    assert norm(diff(E,a))==norm(diff(d,E))==0
    assert a[0]<E[0]<d[0]
    for k,o in Y.items():
        if k in [A,D]:continue
        s,*v=diff(E,o)
        assert sum(sq(x) for x in v)>(abs(s)+5)**2
    return a,d,E
def check_sites(Y,points,degenerate=False):
    a,d,E=corner(Y)
    x,y,z,w=points
    for e in [x-z,w-y,1-x,1-w]:assert e.strict()
    if not degenerate:
        assert z.strict() and y.strict()
    else:assert z.l==y.l==z.h==y.h==0
    # A future null displacement has Euclidean spatial norm equal to
    # the time increment. This common bound suffices by the triangle inequality.
    distance=2*(x*(E[0]-a[0])+w*(d[0]-E[0]))
    assert distance.h<5
    return distance.value()
def quadr(r,s):
    # A point (1-h,k) in a unit interval, squared first and last times r,s.
    # k-h=r-s. Choose the branch near (1,0).
    h=(1+s-r-(sq(1+s-r)-4*s).sqrt())/2
    k=h+r-s
    assert all(t.strict() for t in (h,k,1-h,1-k))
    return h,k
def deletions(ts,Y):
    a,b,c,e,d,f=[I(ts[k]) for k in order] # SQUARED times
    x,y=quadr(a/f,d/f)
    z,w=quadr(e/f,c/f)
    h,k=quadr(b/d,c/d)
    g,l=quadr(a/e,b/e)
    # Set the null coordinates of the middle edge to (sqrt(b),sqrt(b)).
    # Choose opposite large components on the two outer edges.
    def large(E,A):
        q=E-A-b
        return (q+(sq(q)-4*A*b).sqrt())/(2*b.sqrt())
    u=large(e,a);v=large(d,c)
    p=u+b.sqrt()+c/v;r=a/u+b.sqrt()+v
    candidates={
        'bc':([x,y,z,w],f),
        'ac':([x,y,h*x,y+(1-y)*k],f),
        'bd':([z+(1-z)*g,l*w,z,w],f),
        'ad':([(b.sqrt()+c/v)/p,(a/u)/r,(c/v)/p,(a/u+b.sqrt())/r],p*r)}
    out={}
    for miss,(pts,outer) in candidates.items():
        j=check_sites(Y,pts)
        x,y,z,w=pts
        measured=dict(zip(order,[outer*u for u in [(1-x)*y,(x-z)*(w-y),z*(1-w),(1-z)*w,x*(1-y),I(1)]]))
        for key,z0 in measured.items():
            if key==miss:assert z0.h<ts[key] or z0.l>ts[key]
            else:assert z0.l<=ts[key]<=z0.h and z0.h-z0.l<Q(1,10**24)
        out[miss]=dict(normalized_coordinates=[t.value() for t in pts],scale=outer.sqrt().value()/21,
              maximum_external_margin_loss=j,new_time=measured[miss].sqrt().value(),
              times_reproduced=[q for q in order if q!=miss])
    return out
def main():
    Y,ts,rels=wave()
    r2=ts['bc']*ts['ad']/(ts['ac']*ts['bd'])
    R=I(r2).sqrt();root=R.sqrt();eps=(root-1)/(root+1)
    assert eps.l>Q(11,100)
    # At the threshold the outer two legs have zero length. The remaining
    # strict signs persist for all sufficiently small inward perturbations.
    x=R*(ts['bd']/ts['ad']);w=R*(ts['ac']/ts['ad'])
    sites=check_sites(Y,[x,I(0),I(0),w],True)
    out=dict(kind='synthetic exact four-clock witness and deletion controls',
          wave_extra_units=10**7,extra_points=dict(B=B,C=C),endpoints=[A,D],
          timelike=191,spacelike=1954,ordered_pairs=rels,
          independent_wave_coordinate_error="1/100000000",
          tau_squared_exact={k:str(t) for k,t in ts.items()},
          times={k:I(t).sqrt().value() for k,t in ts.items()},
          ratio=R.bounds(),relative_error_infimum=eps.bounds(),
          critical_margin_loss=sites,critical_limit_x_w=[x.value(),w.value()],
          five_time_flat_completions=deletions(ts,Y))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
