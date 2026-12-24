"""Find sufficient sizes for one classical score and where a necessary bound ceases to rule out 90%.
Do not interpret a change in an envelope as the true minimum."""
import math
import numpy as np
from arc_budget import performance, alpha, U, V, w2
from math import pi,sqrt,exp

def boundary(fun,lo=1,hi=10**9):
    while hi>lo+1:
        j=(lo+hi)//2
        if fun(j):hi=j
        else:lo=j
    return int(hi)

def select():
    ans=[]
    for rho in [1/1016,1/508]:
        def score(n):
            x=rho**2
            if n*x>30:return 1
            return min(1,sqrt(1.30e-5/2*((1+x)**n-1-n*x-n*(n-1)*x*x/2)))
        excluded=boundary(lambda n:score(n)>=.8)-1
        best=1e30
        for Q in range(1500000,4000000,50000):
            a=rho*(1-V*pi*pi/Q**2-w2)
            b=rho*(U**2-.01106)
            va=1+rho*14.2
            vb=1+rho*191
            for i in range(110,177):
                frac=i/200
                u=(a-b)*(1-frac)
                v=(a-b)*frac
                A=u*u/(2*(va+16*u/3))
                T=v*v/(2*(vb+16*v/3))
                n=boundary(lambda n:exp(-n*A)+Q*exp(-n*T)<.2)
                if n<best:
                    best=n
                    opt=dict(Q=Q,frac=frac,true_mean_lower=a,null_mean_upper=b,A=A,T=T)
        ans.append(dict(rho=rho,excluded_upto=excluded,suffices=best,ops=opt))
    j=boundary(lambda n:performance(n,alpha)['quant_ub']>=.8,10000,20000)
    k=boundary(lambda n:performance(n,alpha)['quant_lb']>=.8,30000,80000)
    return dict(classical=ans,quant_lower=performance(j-1,alpha),quant_upper=performance(k,alpha))
if __name__=='__main__':
    import json
    print(json.dumps(select(),indent=2))
