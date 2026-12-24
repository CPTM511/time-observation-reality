"""Infer relative lapse from spatial first derivatives of interval entropy.
Units: proper distance for derivative, signal speed 1, natural logs.
D[i,j] means derivative with respect to position i of symmetric S[i,j].
No times, flux values, temperatures, nor metric parameters as inputs.
"""
from itertools import combinations
from math import log, log1p, sqrt, exp, sinh, expm1
import numpy as np
from scipy.optimize import brentq

def need(x,m):
    if not x:raise ValueError(m)
def coefficients(four):
    a,b,c,d=four
    return [[(a,b,1),(c,d,1),(a,c,-1),(b,d,-1)],
            [(a,d,1),(b,c,1),(a,c,-1),(b,d,-1)]]
def gradients(D,four):
    U=np.zeros((2,len(D)))
    for k,row in enumerate(coefficients(four)):
        for i,j,g in row:
            U[k,i]+=g*D[i,j]
            U[k,j]+=g*D[j,i]
    return U
def matrix(D,all_sets=False):
    p=len(D)
    need(p>=4,'four endpoints needed')
    rows=(combinations(range(p),4) if all_sets else (range(k,k+4)for k in range(p-3)))
    return np.vstack([gradients(D,sites)for sites in rows])
def five(D,all_sets=False):
    """With p>5 this is the total least squares extension (row normalised)."""
    need(len(D)>=5,'five endpoints needed')
    A=matrix(D,all_sets)
    norms=np.linalg.norm(A,axis=1)
    need(min(norms)>0,'vanishing row')
    A=A/norms[:,None]
    _,s,Vh=np.linalg.svd(A,full_matrices=True)
    gap=s[len(D)-2]
    need(gap>1e-13*s[0],'singular')
    v=Vh[-1]
    need(min(v)>0 or max(v)<0,'nonpositive')
    return v/v[0],gap,np.linalg.norm(A@v)

def lsinh(x):
    return x+log(-expm1(-2*x))-log(2)
def lsc(x):
    if x<1e-3:
        u=x*x
        return u*(1/6-u*(1/180-u/2835))
    if x<3:return log(sinh(x)/x)
    return lsinh(x)-log(x)
def F(k,d):
    if k*d>3:return (1-k)*d+log(k)+log1p(-exp(-2*d))-log1p(-exp(-2*k*d))
    return lsc(d)-lsc(k*d)
def invert(k,y):
    need(y>0 and 0<=k<1,'domain')
    hi=(y+1)/(1-k)
    while F(k,hi)<y:hi*=2
    return brentq(lambda t:F(k,t)-y,0,hi,xtol=5e-15,rtol=2e-15)
def infer_k(y):
    """Infer k=T_cold/T_hot from the first three points. Boundary clipping
    at k=0 is allowed only for a dimensionless residual of <=2e-10."""
    a,b,c=y[0,1],y[1,2],y[0,2]
    need(c>a+b,'nonconvex')
    def test(u):
        if u>=1:return (a+b)/c-1
        k=sqrt(u)
        return (invert(k,a)+invert(k,b))/invert(k,c)-1
    z=test(0.)
    if abs(z)<=2e-10:return 0.
    need(z>0,'no_nonnegative_k')
    return sqrt(brentq(test,0.,1.,xtol=5e-15,rtol=2e-15))

def split(S,D,c):
    """Return two logarithmic distance tables via chiral cross ratios."""
    need(len(D)==len(S)==4 and c>0,'4 sites, c>0')
    logs=np.array([sum(g*S[i,j]for i,j,g in row)for row in coefficients(range(4))])*6/c
    P,Q=np.exp(logs)
    total=1+P-Q
    disc=total**2-4*P
    need(disc>0,'unresolved_sectors')
    z2=(total+sqrt(disc))/2
    z1=P/z2
    need(0<z1<z2<1,'invalid_roots')
    G=np.linalg.solve([[1.,1.],[-z1/(1-z1),-z2/(1-z2)]],6/c*gradients(D,range(4)))
    ans=[]
    for z,g in zip((z1,z2),G):
        need(all(g*np.array([-1,1,-1,1])>0),'invalid_gradient')
        LD=np.zeros((4,4))
        for i,j in combinations(range(4),2):
            factor=1-z if (i,j) in ((0,1),(2,3)) else ((1-z)/z if (i,j) in ((0,2),(1,3)) else (1-z)**2/z)
            LD[i,j]=LD[j,i]=.5*(log(factor)-log(abs(g[i]))-log(abs(g[j])))
        ans.append(LD)
    return ans

def four(S,D,c):
    """Return N_i/r_hot, r_hot * optical distances, k, and consistency residual.
    Extrapolating inconsistent data is diagnostic only.
    """
    hot,cold=split(S,D,c)
    y=hot-cold
    need(min(y[i,j] for i,j in combinations(range(4),2))>0,'branch_order')
    k=infer_k(y)
    d=np.zeros((4,4))
    p=np.zeros((4,4))
    for i,j in combinations(range(4),2):
        d[i,j]=d[j,i]=invert(k,y[i,j])
        p[i,j]=p[j,i]=hot[i,j]-lsinh(d[i,j])
    z=p[0,1]+p[0,2]-p[1,2]
    nu=np.array([z]+[2*v-z for v in p[0,1:]])
    consistency=max([abs(d[i,j]+d[j,h]-d[i,h])for i,j,h in combinations(range(4),3)]
                    +[abs(2*p[i,j]-nu[i]-nu[j]) for i,j in combinations(range(4),2)])
    need(np.max(abs(nu))<680,'numerical_range')
    return np.exp(nu),d,k,consistency
