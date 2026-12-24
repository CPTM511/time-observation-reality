"""H. Late background comparison. No inference about the production of the acoustic ruler.
Separate quadratures and conservative phase-dependent bounds for an entire sign class.
"""
from math import sqrt,pi,exp,log
import json
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
import numpy as np
from numpy.polynomial.legendre import leggauss
from bao_data import read
def fit(m,source='raw',B=1e8,rho=1e-5):
    z,y,C=read(source)
    I=np.linalg.inv(C)
    E=lambda a: sqrt(1e-4+m*a+(1-m-1e-4)*a**4)
    terms=[]
    diffs=[]
    qerr=[]
    x,w=leggauss(64)
    def time(a):
        t=quad(lambda a:1/E(a),a,1,epsabs=1e-13,epsrel=1e-13)[0]
        q=(1-a)/2*(w@np.array([1/E(a+(1-a)*(v+1)/2)for v in x]))
        qerr.append(abs(t-q))
        return t
    span=time(.25)
    b=sqrt(3)/(8*B)
    for s in z:
        a=1/(1+s)
        low=a*exp(-b*span)
        high=a*exp(b*span)
        assert .25<low<=high<1
        h=a*a/E(a)
        d=time(a)
        # a'/a lies between E(low)/high and E(high)/low, differentiate 1+z including ln A.
        hmax=a/(E(low)/high-b)
        hmin=a/(E(high)/low+b)
        assert hmin<=h<=hmax
        diffs.extend([max(high-a,a-low)/E(low),max(h-hmin,hmax-h)])
        terms.extend([d,h])
    t=np.array(terms)
    c=t@I@y/(t@I@t)
    err=c*t-y
    d2=float(err@I@err)
    increments=c*np.array(diffs)
    extra=sqrt(increments@np.abs(I)@increments)
    return dict(source=source,Omega_m=float(m),span=span,phase_slope=b,scale=c,chi2=d2,dist=sqrt(d2),
        worst_delta=extra,dist_upper=sqrt(d2)+extra,max_error=max(qerr),center=(c*t).tolist(),allowances=increments.tolist(),
        siren_log_ratio=b*span+.5*log((1-rho*rho)/(1-16*rho*rho)))
def local(B,rho):
    # At a_o=1, a'=1. Gradient and covariant Hessian in Damour's normalization.
    rad=rho/sqrt(3)
    tangent=sqrt(1-rho**2)/(4*sqrt(3)*B*rho)
    t2=rad*rad+tangent*tangent
    h2=3*B**2*rho**2/(1-rho**2)
    mix=tangent/(sqrt(3)*rho)
    gamma=2*t2/(1+t2)
    beta=(rad*rad/3+(1/3+1/(2*h2))*tangent*tangent)/2
    b0=sqrt(3)/(16*B)
    beta2dr=2*rho**2/3+(1/2+sqrt(3)/(4*B))/(12*B**2*rho**2)
    gprime=2*(b0+rho**2/(1-rho**2))+beta2dr
    return dict(B=B,rho=rho,Omega_Y=1.5*rho**2,alpha2_max=t2,abs_gamma_minus_1=gamma,abs_beta_minus_1=beta,
            radial=rad,tangent_max=tangent,max_hessian_cross=mix,
            max_abs_dlnGcav_dlnahat=gprime/(1-b0),per_y_given_H=7.2e-11*gprime/(1-b0))
def main():
    out=[]
    for source in ['raw','rounded']:
        g=lambda m:fit(m,source)['chi2']
        opt=minimize_scalar(g,method='bounded',bounds=(.2,.4),options={'xatol':1e-11})
        out.extend([fit(x,source) for x in (.30,.31,.32,opt.x)])
    return dict(fit=out,examples=[local(B,r)for B,r in [(1e8,1e-5),(1e8,5e-5),(1e8,1e-4),(1e3,1e-3)]])
if __name__=='__main__':print(json.dumps(main(),indent=2))
