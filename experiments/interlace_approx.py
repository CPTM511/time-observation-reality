"""Numerical exploration of synthetic shells. Never fit observational data here."""
import math
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np,json
A=1/65
B=4096/4097
U=19/20
C=17/25
def K(a,v):
    return (v*a*a+(1-v))**.5
def base():
    return C,[(A,8/125),(U,32/125)]
def energy(a,M):
    c,s=M
    return c*a**4+sum(x*K(a,v) for v,x in s)
def ell(a,M):
    return energy(a,M)**(-.5)
def quadric(a,b,r,M):
    return quad(lambda x:x**r*ell(x,M),a,b,epsabs=1e-13,epsrel=1e-13,limit=256)[0]
def pair(a,h,c,v0,v1):
    k=(h-a**4*c)/(1-c)
    r=(k-K(a,v1))/(K(a,v0)-K(a,v1))
    return c,[(v0,r*(1-c)),(v1,(1-r)*(1-c))]
def single(a,h,c):
    k=(h-a**4*c)/(1-c)
    return c,[((1-k*k)/(1-a*a),1-c)]
def explore(a):
    M=base()
    h=energy(a,M)
    J=quadric(a,1,0,M)
    v0=single(a,h,C)[1][0][0]
    def solve(f,l,u):
        z=brentq(lambda x:quadric(a,1,0,f(x))-J,l,u,xtol=1e-15)
        return f(z)
    right=solve(lambda v:pair(a,h,C,v,B),A,v0)
    r0=max(0,(K(a,B)-h)/(K(a,B)-a**4))
    r1=(K(a,A)-h)/(K(a,A)-a**4)
    models={'left':M,'right':right,
        'minC':solve(lambda c:single(a,h,c),r0,C),
        'maxC':solve(lambda c:pair(a,h,c,A,B),C,r1)}
    def diff(F,R):
        gap=[quadric(a,1,r,F)/quadric(a,1,r,R)-1 for r in (1,-1,-2)]
        root=brentq(lambda x:energy(x,F)-energy(x,R),a+(1-a)*.0001,1-(1-a)*.0001,xtol=1e-14)
        return dict(relative=gap,where=root,redshift=1/root-1,partial=quadric(root,1,0,F)-quadric(root,1,0,R))
    return dict(alpha=a,models=models,eta=J,anchor_h=h,anchored=diff(M,right),free=diff(models['maxC'],models['minC']))
if __name__=='__main__':
    print(json.dumps([explore(a) for a in (1/32,100/333,.5)],indent=1,default=float))
