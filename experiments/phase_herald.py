"""Prospective exact power for the perfect delayed-choice two-axis design.
An adversary may choose whether to herald from the past. Conditional on a
herald, successful choices are generated privately. Compare to the alternative
of iid clock preparations. No data or ideal filters claimed.
"""
from flint import arb,ctx
from pathlib import Path
import json
ctx.prec=180
a=arb("0.01")
v=(1+arb(2).sqrt()/2)/2
bf=arb.pi()*arb('429228066418007.008')*arb('9.803')/(2*299792458**2)
L=30
assert v**L<a and v**(L-1)>a
def failure(n,h,random):
    mass=(1-h)**n
    tot=arb(0)
    for j in range(L):
        if j>n:break
        tot+=mass*(1-a/v**j if random else 1)
        mass*=((n-j)*h/((j+1)*(1-h)))
    return tot
def solve(z,random):
    h=2*(arb(str(z))*bf).sin()**2
    l=0;r=2
    goal=arb(".1")
    while failure(r,h,random)>goal:r*=2
    while r-l>1:
        m=(l+r)//2
        x=failure(m,h,random)
        if x>goal:l=m
        else:r=m
    y=failure(r,h,random);prev=failure(l,h,random)
    assert prev>goal and y<=goal
    return dict(n=r,previous_failure=str(prev),failure=str(y))
def main():
    hs=[.01,.1,.54,1.,6.495,10.]
    return dict(type='iid power for g=1, fair choices; prospective 180-bit bounds',
       alpha=.01,miss=.1,all_match_limit=30,
       pass_bound_per_herald=str(v),false_positive_at_30=str(v**30),
       table=[dict(J=z,randomized=solve(z,True),no_randomization=solve(z,False)) for z in hs])
if __name__=='__main__':print(json.dumps(main(),indent=2))
