"""H. Verify the numerical decision gap independently.
Intervals for trigonometric input, integer powers for sectors, integer square roots for sums.
No use of arc_spectrum or floating point transforms except numeric display fields.
"""
import math,json
from flint import ctx,arb,fmpz_poly
ctx.prec=240
def rig(h,q,bits=66):
    k=h+1
    R=h*q+1
    lev=[]
    plus=fmpz_poly()
    minus=fmpz_poly()
    for x in range(1,q):
        y=arb(1)
        label=0
        for i in range(1,h+1):
            r=pow(x,i,q)
            y*=1-(2*arb.pi()*r/q).cos()
            label+=r*R**(i-1)
        y*=(2*arb.pi()*pow(x,k,q)/q).cos()
        b=(y*y*(1<<bits)).floor().unique_fmpz()
        assert b is not None and b>0 and (y>0 or y<0) and label not in lev
        lev.append(label)
        plus[label]=b
        minus[label]=b if y>0 else -b
    mass=int(plus(1))
    P=plus**k
    Q=minus**k
    L=U=s2=p2=count=0
    for j in range(len(P)):
        x=int(P[j])
        y=int(Q[j])
        assert x>=abs(y)
        p2+=x*x
        if x==abs(y): continue
        t=x*x-y*y
        s2+=t
        r=math.isqrt(t)
        L+=r
        U+=r+int(r*r<t)
        count+=1
    # Squared distance of normalized vectors <= 2(1-sqrt(A/(A+d))) <= d/A.
    # Sum of k-copy trace distances for both models <=2*k*sqrt(d/A).
    delta=2*k*(arb(q-1)/mass).sqrt()
    dl=arb(L)/mass**k-delta
    du=arb(U)/mass**k+delta
    unblur=(arb(2*s2)).sqrt()/mass**k/2+delta
    report=(arb(2*s2)).sqrt()/mass**k/2**(k+1)+delta
    if h==2 and q==509:
        assert dl>arb('0.5490409') and du<arb('0.5490411')
        assert report<arb('0.00017019') and unblur<arb('0.001362')
    return dict(h=h,q=q,degree=max(lev),common=count,weight_bits=bits,denominator=str(mass),
        floor=str(L),ceil=str(U),sum_of_squares=str(s2),p2=str(p2),error=str(delta),trace_low=str(dl),trace_high=str(du),
        local_TV_upper=str(report) if h>=2 else None,pure_phase_TV_upper=str(unblur) if h>=2 else None)
if __name__=='__main__':print(json.dumps([rig(2,q) for q in (13,31,61,127,251,509)]+[rig(3,17)],indent=2))
