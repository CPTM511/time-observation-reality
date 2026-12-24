"""Second, tolerance-driven design. Verify fixed-angle guarantees and
a pair of fixed count tests with rational tails. No experimental shots.
"""
from fractions import Fraction as F
from math import isqrt,comb
import json
def floorroot(v):
    H=10**14
    return F(isqrt(v*H**2),H)
def bins(n,k,p):
    # P[#hits >= k]. Work with integers, round only at the very end.
    a=p.numerator;b=p.denominator-a
    top=comb(n,k)*a**k*b**(n-k);total=top
    for j in range(k,n):
        top,rem=divmod(top*((n-j)*a),(j+1)*b)
        assert not rem
        total+=top
    return F(total,(a+b)**n)
def check(v,sp,loss,n,k):
    # Rounded *down* in the quantum ingredients to keep rational bases small.
    p0=(F(4,5)+F(3,40)*floorroot(7)*F(785,1000))
    p=F(1,2)+(p0-F(1,2))*v-sp-loss
    p=F((p*10**9)//1,10**9)
    q=F(91,96)+sp
    a=bins(n,k,q);b=bins(n,k,p)
    assert a<F(1,100) and b>F(9,10)
    return dict(v=float(v),spam=float(sp),lost=float(loss),n=n,k=k,lower=str(p),upper=str(q),
          false_alarm_upper=float(a),power_lower=float(b))
def main():
    s0=F(143,200);s1=F(29,40)
    assert s0**2>F(1,2) and 1-s0**2<F(49,100)
    assert 391*s0**2>9*(1-s0**2)
    a=floorroot(391*759)/800;b=F(87,800);c=F(3,20)*s0
    assert min(a+c,(1+a-b)/2)>F(785,1000)
    return dict(type='prospective exact count check',sin_rotation='3/20',s_interval=[str(s0),str(s1)],
        g_active_lower=float(a+c),g_arm_lower=float((1+a-b)/2),g_separate_upper=.7,
        plans=[check(F(1),F(0),F(0),9752,9295),check(F(997,1000),F(1,2000),F(1,2000),24572,23385)])
if __name__=='__main__':print(json.dumps(main(),indent=2))
