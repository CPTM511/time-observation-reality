"""Design stress test: Gaussian phase blur plus a fraction of uniform phases.
Uses only the reference rates, position grid and nominal instrument, not fringe counts, to refine parameters."""
from na_fit import *
def matrices(absorb,dm,dv,nh=6):
    m,v,w=grid()
    tilted=w*np.exp(dm*(m-w@m)/14.66+dv*(v-158.)/9.)
    tilted/=tilted.sum()
    B=[]
    for k in range(nh+1):
        S=signal(k,m,v,abslevel=absorb)
        D=clock(k,m,v,nz=801,zmax=10.)
        B.append([S@tilted,S@(tilted*np.exp(-D/2.84))])
    return np.array(B)
def fitblur():
    a=matrices(1.,0.,0.)[:,0,:]
    b=matrices(.99578,.05180,-.01854)[:,1,:]
    j=np.arange(len(a))[:,None,None]
    basis=np.cos(j*(angles-2.5))*(1+(j>0))*full[:,None]
    def curves(t,g,w0=1.):
        damping=np.where(j>0,w0*(g/w0)**(j*j),1.)
        return np.sum(t[:,idx,None]*basis*damping,axis=0)
    def f(p,detail=False):
        w0,g=p
        mu=curves(a,.68,w0)
        nu=curves(b,g)
        err=(nu-mu)/np.sqrt(mu)
        if not detail:return err.ravel()
        return dict(w=w0,g=g,x2=(err**2).sum(),max=np.max(abs(nu/mu-1)))
    opt=so.least_squares(f,[.72,.95945],bounds=([.68001,.8],[1.,1.]),ftol=1.e-13)
    return dict(estimate=f(opt.x,True),round=f(np.round(opt.x,5),True),one=f([1.,opt.x[1]],True),sensitivity=[f([i,opt.x[1]],True) for i in [.68,.69,.7,.71,.72,.73,.74,.75]])
if __name__=='__main__':emit(fitblur())
