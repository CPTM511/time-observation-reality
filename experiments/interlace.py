"""Certified synthetic expansion histories. Input mean and distance from one exact spectrum.
Two row types: expansion at endpoint(s), conformal width. No observed data.
Run on its own, or with --search to regenerate the starting points for bracketing.
"""
from flint import arb as R, arb_series as S, arb_poly as P, ctx
from fractions import Fraction as Q
from functools import lru_cache
import json,sys
ctx.cap=94
ctx.prec=228
A=R(1)/65
B=R(4096)/4097
U=R(19)/20
C=R(17)/25
L=(C,[(A,R(8)/125),(U,R(32)/125)])
ranges=[Q(1,32),Q(100,333),Q(1,2)]
seeds=[('0.75633','0.6483','0.7359','0.30729','0.37716'),
       ('0.49684','0.66235','0.69214','0.52357','0.55416'),
       ('0.34562','0.66981','0.68485','0.68075','0.69476')]
def arb(q):return R(q.numerator)/q.denominator
def K(a,v):return ((a*a)*v+(1-v)).sqrt()
def E(a,m):return a**4*m[0]+sum(K(a,v)*x for v,x in m[1])
def h0(a):return E(a,L)
def pair(a,c,v):
    k=(h0(a)-c*a**4)/(1-c)
    f=(k-K(a,B))/(K(a,v)-K(a,B))
    return c,[(v,(1-c)*f),(B,(1-c)*(1-f))]
def single(a,c):
    k=(h0(a)-c*a**4)/(1-c)
    return c,[((1-k*k)/(1-a*a),1-c)]
def rules(m):
    assert m[0]>=0 and m[0]<R(3)/4 and sum(z for _,z in m[1])>R(1)/4
    assert all(v>0 and v<1 and z>0 for v,z in m[1])
def panel(p,q):
    t=S([p,p])
    inv=t.inv()
    base=[S([1]),t,inv,inv*inv]
    return p,t,(q-p)/p,base
@lru_cache(None)
def panels(a):
    pts=[a]+[Q(r,16)*2**0/2**k for k in range(5,0,-1) for r in range(16,32) if Q(r,16)/2**k>a]+[Q(1)]
    return [panel(arb(p),arb(q)) for p,q in zip(pts,pts[1:])]
def area(alpha,m,upto=None,onlyM=False):
    rules(m)
    parts=panels(alpha)
    if upto is not None:
        assert arb(alpha)<upto and upto<1
        # Partial integral from the specified interior point to 1.
        batch=[s for s in parts if s[0]>upto]
        endpoint=batch[0][0] if batch else R(1)
        parts=[panel(upto,endpoint)]+batch
    result=[R(0) for _ in range(1 if onlyM else 4)]
    for p,t,q,base in parts:
        assert q>0 and q<R("0.0626")
        rem=R(0,2*10**5*(4*q)**ctx.cap)
        d=E(t,m).rsqrt()*p
        for j in range(len(result)):
            coeff=(d*base[j]).coeffs()
            result[j]+=P(coeff).integral()(q)+rem
    return result
def box(f,h,r='1e-27'):
    # Secant search is exploratory. Inclusion follows only from the two endpoint tests.
    x=R(h)
    for k in range(5):
        s=R('1e-13')
        fx=f(x)
        x=(x-fx*s/(f(x+s)-fx)).mid()
    width=R(r)
    a,b=f(x-width),f(x+width)
    assert (a*b)<0,(a,b)
    return R(x,width),[a.str(9),b.str(9)]
def fmt(v,n=22):return v.str(n)
def rep(m,y):
    return dict(c=fmt(m[0]),particles=[[fmt(v),fmt(x)] for v,x in m[1]],eta_T_L1_L2=list(map(fmt,y)))
def solve(alpha,guess):
    a=arb(alpha)
    y0=area(alpha,L)
    transforms=[lambda v:pair(a,C,v),lambda c:single(a,c),lambda c:pair(a,c,A)]
    models=[L];y=[y0];signs=[]
    for i,make in enumerate(transforms):
        z,sg=box(lambda x: area(alpha,make(x),onlyM=True)[0]-y0[0],guess[i])
        m=make(z)
        for v,x in m[1]:
            assert v is A or v is B or A<v<B
        rules(m)
        models.append(m);signs.append(sg)
        y.append(area(alpha,m))
        assert (y[-1][0]-y0[0]).contains(0) and (E(a,m)-h0(a)).contains(0) and E(R(1),m).contains(1)
    assert models[2][0]<C<models[3][0]
    def compare(i,j,g):
        # high T vs low T
        F,G=models[i],models[j]
        rel=[x/z-1 for x,z in zip(y[i][1:],y[j][1:])]
        assert rel[0]>0 and rel[1]<0 and rel[2]<0
        r,sg=box(lambda x:E(x,F)-E(x,G),g,'1e-21')
        P0=area(alpha,F,r,True)[0]
        P1=area(alpha,G,r,True)[0]
        assert P0>P1
        return dict(high_T=i,low_T=j,ratio_minus_one=list(map(fmt,rel)),a_star=fmt(r,18),
            z_star=fmt(1/r-1,18),M_difference=fmt(P0-P1,18),M_difference_over_full=fmt((P0-P1)/y0[0],18),
            partial_low_T=fmt(P1,18),M_relative_at_star=fmt(P0/P1-1,18),crossing_signs=sg)
    return dict(alpha=str(alpha),initial_B_squared=fmt(h0(a)),root_signs=signs,
        spectra=[rep(m,z) for m,z in zip(models,y)],fixed=compare(1,0,guess[3]),free=compare(3,2,guess[4]))
if __name__=="__main__":
    if "--search" in sys.argv:
        import interlace_approx as ia
        for a in ranges:
            b=ia.explore(float(a))
            print(b['models']['right'][1][0][0],b['models']['minC'][0],b['models']['maxC'][0],
                  b['anchored']['where'],b['free']['where'])
    else:
        print(json.dumps(dict(type="synthetic closed interval bounds, not evidence for a cosmology",
            labels=['fixed_low_T','fixed_high_T','free_low_T','free_high_T'],
            bits=ctx.prec,order=ctx.cap,cases=[solve(a,g) for a,g in zip(ranges,seeds)]),indent=2))
