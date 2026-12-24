"""Find a normal direction in a synthetic 4+1 model; not an inference procedure."""
from wave_bridge import Y,labels,np
from scipy.optimize import differential_evolution
A=Y[2];D=Y[labels.index('S235')];Z=np.delete(Y,[2,labels.index('S235')],axis=0)
l=D-A;t=l[0];r=l[1:];q=t*t-r@r;m=(D+A)/2
def corner(s):
    dire=s/(s@s)**.5
    return m+np.r_[dire@r,q**.5*dire+r*(dire@r)/(t+q**.5)]/2
def margins(w):
    g=w-Z
    return (g[:,1:]**2).sum(axis=1)**.5-np.abs(g[:,0])
def obj(s):return -min(margins(corner(s)))
if __name__=='__main__':
    z=differential_evolution(obj,[(-1,1)]*4,seed=77,tol=1e-8)
    print('slack',-z.fun,'direction',z.x,'E',corner(z.x),'F',q)
    print('margins:',sorted(margins(corner(z.x)))[:8])
