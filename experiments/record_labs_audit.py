"""A second calculation of the rectangular ion and muon bounds.
Use only integer square roots and rational arithmetic. Also stress-test
the cross-speed inequality on reproducible spectra. No particle event data.
"""
import json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,sqrt
from random import Random
src=json.loads((Path(__file__).parent/'record_labs.json').read_text(),parse_float=F)
def root(r,up=0):
    S=10**32
    return F(isqrt(r.numerator*S*S//r.denominator)+up,S)
def close(x,y):
    assert abs(x-y)<F(3,10**14)*max(abs(y),F(1,10**8)),(x,y)
def boxes(c):
    k=c['multiples']
    a,p,r,s=[F(x)/100 for x in [38422553498,77721032698,54645514300,54647496070]]
    p0=p-F(5,4)*k;p1=p+F(5,4)*k
    a0=a-F(8,5)*k;a1=a+F(8,5)*k
    u=k*F(43,100)
    hi=root(a1*p1/((r-u)*(s-u)),1)
    lo=root(a0*p0/((r+u)*(s+u)))
    close((hi-1)*10**9,c['R_minus_1_ppb'][1]);close((lo-1)*10**9,c['R_minus_1_ppb'][0])
    # via rapidity ratio at the low endpoint
    z=p0*(s-u)/(a1*(r+u))
    gamma=(z+1)/(2*root(z,1))
    mean=(hi-1)/(gamma-1)
    mh=(F(29327+4*k,1000)**2-1)/(gamma**2-1)
    b=root(1+mh*(hi**2-1),1)-1
    close(mean,c['mean_upper']);close(b,c['high_speed_upper'])
    m=c['least_odd_m']
    assert m%2==1 and (m-2)*mean<1<m*mean
    outside=[]
    for i,T,err in [('plus',64419,58),('minus',64368,29),('combined',64378,26)]:
        x=F((29327-4*k)*(219711-8*k),100000*(T+err*k))-1
        if x>b:outside.append(i)
    assert outside==c['disjoint_outer']
    return dict(k=k,mean_upper_times_1e12_ceiling=-(-mean*10**12//1),
                high_ceiling_times_1e12=-(-b*10**12//1),odd_m=m,nonoverlap=outside)
def check():
    rng=Random(54823)
    count=0
    for k in [1,2,3,4,9,100]:
        for i in range(500):
            g=1+rng.random()*3
            h=g+rng.random()*30
            x=[rng.random() for _ in range(k)]
            def q(r):
                return sum(sqrt(1+(r*r-1)*z) for z in x)/k
            a=q(g);b=q(h)
            assert 1+(h-1)*(a-1)/(g-1)-1.e-9<=b<=sqrt(1+(h*h-1)*(a*a-1)/(g*g-1))+1.e-9
            count+=1
    return count
if __name__=='__main__':print(json.dumps(dict(rational=[boxes(c) for c in src['sensitivity_rectangles']],simulation=check()),indent=2))
