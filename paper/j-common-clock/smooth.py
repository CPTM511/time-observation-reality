"""Test the smooth-probe limit using the entire joint eigensystem, by sector.
The fixed two-site pulse at the center is a negative control."""
from bridge import *
from scipy.linalg import eigh_tridiagonal
from scipy.special import expit

def logarithms():
    d={}
    with (root/'uniform_all.csv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f):
            d.setdefault(int(r['N']),[]).append(float(r['logit']))
    return d

def case(N,logs,table,counts):
    j=np.arange(1,N)
    t=j*(N-j)/N
    lam,V=eigh_tridiagonal(np.zeros(N),t,lapack_driver='stev')
    xi=np.array([-x for x in logs]+([0]if N%2 else [])+logs[::-1])
    h=-xi
    p=expit(xi)
    # Keep a relative difference where both probabilities are close to 1.
    dc=p[None,:]-p[:,None]
    ii=xi>0
    dc[np.ix_(ii,ii)]=(expit(-xi[ii])[:,None]-expit(-xi[ii])[None,:])
    err=h+pi*lam
    lim=np.log(N)
    for c in [.25,.5,1.,2.,5.]:
        ix=np.abs(lam)<=lim*c
        counts.append([N,c,lim*c,int(ix.sum()),max(abs(err[ix]),default=0.),
                       np.max(abs(p[ix]-expit(pi*lam[ix])),initial=0.),
                       np.max(expit(-abs(xi[~ix])),initial=0.)])
    for u,m,width in [(.5,3,N/8),(.25,2,N/8),(.5,3,1.),(.5,1,N/8)]:
        a=np.maximum(1.-((np.arange(N)+.5-u*N)/width)**2,0.)**m
        for finite in (True,False):
            z=np.expm1(1j*pi/2*a) if finite else a
            # Off-diagonal matrix elements of phase gate or infinitesimal generator.
            # Diagonal terms drop out.
            B=V.T@(z[:,None]*V)
            d=np.sum(abs(B)**2*dc,axis=1)
            direct=(t@(abs(np.diff(z))**2))
            assert abs(d.sum())<1e-10 and abs(-pi*lam@d-direct)<2e-9
            cost=h@d
            residual=err*d
            s=abs(lam)<=lim/2
            a1=abs(lam)>lim*2
            table.append([N,u,m,width,'finite' if finite else 'quadratic',
                          cost,direct,cost/direct-1,abs(residual).sum(),abs(residual[s]).sum(),
                          abs(residual[~s&~a1]).sum(),abs(residual[a1]).sum()])
        if N==1024:print(u,m,width,'residual',table[-2][7],table[-1][7],flush=True)

def run():
    table=[];counts=[]
    for n,ls in logarithms().items():
        if n>=16 and n%8==0:case(n,ls,table,counts)
    report('smooth','N u m width profile D geom relative L1 L1_inner L1_middle L1_outer',table)
    report('transition','N factor cut count err_logit err_probability max_leak',counts)
if __name__=='__main__':run()
