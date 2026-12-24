"""Two qutrits. Direct CP-map evaluation vs analytic window formulas and activity of reference energy gaps."""
import json, math
from math import sqrt,sin,pi,comb
import numpy as np
from scipy.stats import binom
from resonance import multiplicity,traceval

def receiver(a):
    z=np.array([np.kron([1,1,r],[1,1,r])/3 for r in [1,-1]])
    levels=np.add.outer(range(3),range(3)).ravel()
    mask=np.equal.outer(levels,levels)
    d=(np.outer(z[0],z[0])-np.outer(z[1],z[1]))*mask
    G=a*np.sinc(a*np.subtract.outer(range(3),range(3)))
    D,U=np.linalg.eigh(G)
    K=(U*np.sqrt(np.maximum(D,0)))@U.T
    F,V=np.linalg.eigh(np.eye(3)-G)
    A=np.zeros((4,4,3))
    A[0,:3,:]=K
    A[1:,3,:]=((V*np.sqrt(np.maximum(F,0)))@V.T)
    assert np.max(abs(sum(t.T@t for t in A)-np.eye(3)))<1e-12
    out=np.zeros((16,16))
    for P in A:
        for Q in A:
            Y=np.kron(P,Q)
            out+=Y@d@Y.T
    diag=np.diag(out).reshape(4,4)
    tv=(abs(diag[:3,:3].sum())+abs(diag[3,:3].sum()+diag[:3,3].sum())+abs(diag[3,3]))/2
    tr=abs(np.linalg.eigvalsh(out)).sum()/2
    u=sin(pi*a)/pi
    v=sin(2*pi*a)/(2*pi)
    count=16/9*u*u
    joint=2/9*(a*sqrt(2*(a*a+v*v))+2*u*sqrt(2*a*(a+v))+2*u*u)
    blind=min(a-v,a+v/2-sqrt(v*v/4+2*u*u))
    assert max(abs(count-tv),abs(joint-tr),abs(blind-D[0]))<3e-13
    return [a,float(tr),float(tv),max(0,float(blind)),max(abs(float(tr)-joint),abs(float(tv)-count))]
def exact(b):
    return .5+.5*sum(comb(b,j)*2**(b-j)/3**b*sqrt(1-9.**(-j))for j in range(b+1))
def freq(b,d):
    # Equal-prior ML test on a binomial subset count.
    f1=binom.pmf(np.arange(b+1),b,.5-d)
    f0=binom.pmf(np.arange(b+1),b,.5)
    return .5+.25*abs(f1-f0).sum()
def signs(b,eta):
    # Per-pair Helstrom measurement, only sector=2 is informative, total number of useful pairs observed.
    p=.5+math.sqrt(2)/3*eta**2
    return sum(binom.pmf(t,b,1/3)*(binom.sf(t//2,t,p)+(.5*binom.pmf(t//2,t,p) if t%2==0 else 0)) for t in range(b+1))
def sizes():
    table=[]
    for eta in [1,.9,.7,.5,.3]:
        row=dict(visibility=eta)
        for name,f in [('hit',lambda b:freq(b,16*eta**2/(9*pi**2))),('phase_bit',lambda b:freq(b,8*eta**2/(9*pi))),('joint',lambda b:signs(b,eta))]:
            a,b=0,1
            while f(b)<.9:
                a=b
                b*=2
            while b>a+1:
                c=(a+b)//2
                if f(c)<.9:a=c
                else:b=c
            row[name]=[b,f(a),f(b)]
        table.append(row)
    return table
def references():
    s=[]
    for k in range(2,9):
        for n in range(1,9):
            for b in range(9):
                rr=[[1],[1]*(b+1),[1]+[0]*(b-1)+[1]if b else [1]]
                s.append([k,n,b]+[traceval(*multiplicity(k,n,(0,1,k),{k},x))for x in rr])
    return s
if __name__=='__main__':
    grid=[receiver(i/200)for i in range(201)]
    print(json.dumps(dict(grid=grid,refs=references(),pairs=[exact(b)for b in range(10)],repeats=sizes()),indent=2))
