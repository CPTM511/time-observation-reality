"""Explore whether the same visibilities suffice to guard against an arbitrarily bright extended component.
The scalar flux conditions are distinct from the shape tests. Calibrated amplitude bounds are conditional.
"""
from jet_audit import *
def positive(R,idx,mode):
    k,y,w,f,amp,a=data[idx];H=R/2
    g=clusters(a,mode)
    t=math.sqrt(2*math.log(20))
    phase=abs(k)@[R,H]
    rows=[]
    for p in (0.,.1,.25,.5,1.,2.):
        c=np.maximum(0.,np.cos(np.minimum(phase,math.pi/2)))
        c[phase>=math.pi/2]=0
        for gamma in (1.,.75,.5):
            u=w**gamma*np.where(c>0,c**p,0)
            if u.sum()==0:continue
            u=u/(u@c)
            p0=np.bincount(g,weights=u)
            bz=np.bincount(g,weights=amp*y.real*u)
            lower=1-t*norm(p0)
            top=bz.sum()+t*norm(bz)
            m=top/lower if lower>0 else 1.e8
            rows.append(dict(p=p,gamma=gamma,lower=lower,sum=bz.sum(),err=norm(bz),cap=m))
    return sorted(rows,key=lambda d:d['cap'])
if __name__=='__main__':
    print(json.dumps({str((R,i,mode)):positive(R,i,mode) for R in [4,6] for i in (0,1) for mode in ('row','scan','day')}))
