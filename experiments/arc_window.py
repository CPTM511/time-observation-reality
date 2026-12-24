"""Certificates for a fixed detector interval, the longest time and ordered samples.
Inputs are exact labels, outward intervals and integer polynomial coefficients.
"""
import itertools,json,math
from fractions import Fraction
from flint import ctx,arb,fmpz_poly
from arc_peak import vector
ctx.prec=180

def optical_moment(A,k):
    # Cubic powers of p (amplitudes). Rounding errors bounded using the triangle inequality on l1.
    p=fmpz_poly()
    s=fmpz_poly()
    scale=1<<48
    for t,y in A.items():
        v=(abs(y)*scale).floor().unique_fmpz()
        assert v is not None
        p[int(t)]=v
        s[int(t)]=v if y>0 else -v
    ans=[]
    for r in [p,s]:
        w=r**k
        mass=sum(int(w[j])**2 for j in range(len(w)))
        center=arb(mass)/scale**(2*k)
        err=2*k*sum(map(abs,A.values()))**(2*k-1)*len(A)/scale
        ans.append(center+arb(0,err.upper()))
    return ans
def baseline(n):
    # d=4, r window (1,2). integrate time weights with gap^3 for each successive ball.
    p={4:Fraction(5,31)}
    for _ in range(n-1):
        # Integrate p(s)(r-s)^3 ds from 1 to r and multiply by 5r^4/31
        c={}
        for j,u in p.items():
            for i in range(4):
                v=Fraction(5,31)*u*math.comb(3,i)*(-1)**i/(j+i+1)
                c[8+j]=c.get(8+j,0)+v
                c[7-i]=c.get(7-i,0)-v
        p=c
    return sum(r*Fraction(2**(j+1)-1,j+1) for j,r in p.items())*math.factorial(n)
def power(n,k,area,M,delta,peak,power):
    leading=2**(k-1)*math.comb(n,k)*area**k
    x=arb.pi()*area*M
    assert x<arb.pi()
    ratio=2*n*area*peak/(k+1)
    assert ratio<1
    tail=power*ratio/(1-ratio) if n>k else arb(0)
    return dict(n=n,lo=str(leading*((x.sin()/x)**k*delta-tail)),hi=str(leading*(delta+tail)),
                reltail=str(tail/delta))
def main():
    A=vector()
    m=len(A)
    k=3
    M=max(A)
    v=math.isqrt((2*k*M)**2*m)+1
    B=1000
    H=4*B*v
    eps=arb(3).sqrt()/(2*B)
    V=(8*arb.pi()*B)**3*v/4
    area=arb(3).sqrt()/(2*arb.pi()*H)
    p,s=optical_moment(A,k)
    delta=p-s
    t=sum(y**4 for y in A.values())
    assert (delta-8*arb('2.239991619050219')).abs_upper()<arb('0.0001')
    plus=(10-3*t+p)/8
    minus=(10-3*t+s)/8
    I=baseline(k)
    P=(arb(I.numerator)/I.denominator)*(4*arb.pi()/(3*V))**(k-1)
    # Use the uniform aligned phase bound under the ordered ball walk.
    low=(M*k*2*arb(3).sqrt()/H).cos()
    assert low>0
    massdiff=[str(P*low*delta/8),str(P*delta/8)]
    bound=(2*eps*(k-1)).exp()
    powers=[power(n,k,area,M,delta,sum(map(abs,A.values()))**2,p) for n in (3,75000,1000000)]
    smallest=min(math.prod(abs(j-i) for i in A if j!=i) for j in A)
    lo=area/(m*m)*(2*area/m)**(2*m-2)*arb(smallest)**2
    hi=area/(2*m-1)*(arb.pi()*area)**(2*m-2)*arb(smallest)**2/math.factorial(m-1)**2
    return dict(m=m,M=M,v=v,H=H,V=str(V),area=str(area),inverse_window=str(1/area),p=str(p),s=str(s),delta=str(delta),plus=str(plus),minus=str(minus),
      mu_ordered=str(I),P0=str(P),ordered_gap_bounds=massdiff,ordered_ratio=[str(plus/minus/bound),str(plus/minus*bound)],
      windows=powers,universal_log10=[str(lo.log()/arb(10).log()),str(hi.log()/arb(10).log())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
