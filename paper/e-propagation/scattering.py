"""Infinite nearest-neighbor hopping chain with two incident thermal ensembles.
Indices in the finite central strip label sites j=-3m,...,3m+1. The coordinate of
site j is (j-1/2)/m. A cut b is on the bond between sites b and b+1.
"""
from dataclasses import dataclass
import numpy as np
from scipy.special import expit, xlogy
from scipy.linalg import toeplitz
from scipy.integrate import quad

def require(test,tag):
    if not test:raise ArithmeticError(tag)
def speed(x,delta):
    return 1-delta*np.cos(np.pi*np.clip(x,-3,3)/6)**6
def outline(m,delta):
    require(m%4==0 and m>=4 and 0<=delta<1,'mesh')
    j0=-3*m
    t=speed(np.arange(j0,1-j0)/m,delta)/2
    return j0,t

def column(E,velocity,t):
    """Outward self-energy (E-i*sqrt(1-E^2))/2 at both leads.
    Returns G(E+i0)[:,left] as columns for a vector of energies.
    """
    selfenergy=(E-1j*velocity)/2
    M=np.empty((len(t)+1,len(E)),complex)
    z=E-selfenergy
    for j in reversed(range(len(t))):
        M[j+1]=-t[j]/z
        z=E+t[j]*M[j+1]
    M[0]=1/(z-selfenergy)
    return np.cumprod(M,axis=0)

def fill(E,z):
    return expit(-E/z)if z>0 else np.zeros_like(E)

def both(sign,A):
    return sign[:,None]*A.conj()*sign[None,:]

def quadrature(n,factor,order):
    if order<=1:
        K=2*int(np.ceil(n*factor/2))
        return (np.arange(K//2)+.5)*np.pi/K,np.full(K//2,np.pi/K)
    z,w=np.polynomial.legendre.leggauss(order)
    panels=int(np.ceil(n*factor/(2*order)))
    half=np.pi/(4*panels)
    return (half*(z[None,:]+1+2*np.arange(panels)[:,None])).ravel(),np.tile(w*half,panels)

def cov(m,delta,hot,cold,factor=16,block=1024,order=16):
    j0,t=outline(m,delta)
    n=len(t)+1
    angles,weights=quadrature(n,factor,order)
    K=2*len(angles)
    B=np.zeros((n,n),complex)
    F=np.zeros_like(B)
    moments=np.zeros_like(B)
    J=0.;min_trans=1.
    for start in range(0,K//2,block):
        alpha=angles[start:start+block]
        width=weights[start:start+block]
        E,v=np.sin(alpha),np.cos(alpha)
        L=column(E,v,t)*(v*np.sqrt(width/(2*np.pi)))[None,:]
        G=L.T.conj()
        B+=L@G
        moments+=(L*E[None,:])@G
        f=fill(E,hot/(np.pi*m))
        g=fill(E,cold/(np.pi*m))
        F+=(L*f[None,:])@G+((L*g[None,:])@G)[::-1,::-1]
        trans=2*np.pi/width*np.abs(L[-1])**2
        J+=np.sum(E*v*(f-g)*trans*width)/np.pi
        low=E<min(.3,3.6/(np.pi*m))
        if low.any():min_trans=min(min_trans,np.min(trans[low]))
    # Reflection provides the right incident spectral weight, not equal populations.
    B=B+B[::-1,::-1]
    moments=moments+moments[::-1,::-1]
    s=(-1)**np.arange(n)
    comp=B+both(s,B)
    target=-np.diag(t,1)-np.diag(t,-1)
    first=moments-both(s,moments)
    C=F+both(s,B-F)
    current=-2*t[1:]*t[:-1]*np.diag(C,-2).imag
    meta={'n':n,'K':K,'completeness':np.max(abs(comp-np.eye(n))),
        'H_moment':np.max(abs(first-target)),'hermiticity':np.max(abs(C-C.T.conj())),
        'half':np.max(abs(np.diag(C)-.5)),'current':J,
        'flow_resid':np.max(abs(current-J)),'low_reflect':1-min_trans}
    return (C+C.T.conj())/2,meta

def flat_fourier(m,hot,cold,n,ngrid=65536):
    require(hot>0 and cold>0,'Fourier requires positive temperatures')
    k=2*np.pi*(np.arange(ngrid)+.5)/ngrid
    f=expit(np.pi*m*np.cos(k)/np.where(k<np.pi,hot,cold))
    col=np.fft.ifft(f)[:n]*np.exp(1j*np.pi*np.arange(n)/ngrid)
    return toeplitz(col)

def tdelay(m,delta):
    """Analytic phase slopes at E=0 computed by differentiating the
    outgoing recursion, without entropy or state populations. Integrate
    from bond midpoints by averaging the two adjacent site phases.
    """
    j0,t=outline(m,delta)
    z=.5j
    dz=.5
    step=np.empty(len(t))
    for j in reversed(range(len(t))):
        step[j]=(-dz/z).imag
        z,dz=-t[j]**2/z,1+t[j]**2*dz/z**2
    # Reflection gives reverse channel propagation along the same segment.
    total=step+step[::-1]
    val=np.r_[0,np.cumsum(total)]
    return (val[:-1]+val[1:])/2,step

def clocks(m,delta,cuts):
    j0,t=outline(m,delta)
    slopes,oneway=tdelay(m,delta)
    a=slopes[cuts-j0]
    optics=np.array([quad(lambda u:1/speed(u,delta),0,b/m,
        epsrel=1e-13,epsabs=1e-13)[0]for b in cuts])
    rates=2*t[cuts-j0]
    # Time unit m lattice ticks. This is the relative frequency of an
    # isolated reference dimer, switched independently of the steady state.
    radar=rates[:,None]*abs(a[:,None]-a[None,:])/m
    cont=2*rates[:,None]*abs(optics[:,None]-optics[None,:])
    return rates,radar,cont

def entropy(C):
    vals=np.linalg.eigvalsh(C)
    require(min(vals)>-2e-9 and max(vals)<1+2e-9,('unphysical',min(vals),max(vals)))
    v=vals.clip(0,1)
    return -np.sum(xlogy(v,v)+xlogy(1-v,1-v))
