"""Sharper scan-cluster bound by retaining the full vector response on the sky.
Shape dispersion within the assumed support is unrestricted. No new template fitting.
"""
from jet_sign import *
def one(R,key,cap,h=.25,mode='scan'):
    rec=read('jet_union'+str(R))
    M=[rebuild(R,e)for e in rec['rows']]
    k,y,w,f,amp,a=data[key]
    g=clusters(a,mode)
    x,z=grid_xy(k,R,h)
    # exposure groups are kept intact across both real & imaginary data
    coeff=np.array([p[key]for p in M])
    n=len(coeff)
    total=np.zeros((n,x.shape[0],z.shape[1]));errs=[];obs=[]
    for i in np.unique(g):
        sl=g==i;v=coeff[:,sl]
        meas=(v@y[sl]).real
        b=v*(cap/amp)
        F=((x[:,sl][None,:,:]*b[:,None,:])@z[sl]).real
        total+=(F-meas[:,None,None])**2
        errs.append((abs(b)@(k[sl]**2).sum(1))*(h**2/8))
        obs.append(meas)
    norm0=norm(obs,axis=0)
    norm1=np.sqrt(np.max(total,axis=(1,2)))+norm(errs,axis=0)+1.e-6
    return np.array(obs).sum(0), np.maximum(norm0,norm1),norm0,norm1
def run(R,cap,h):
    a,b=[one(R,key,cap,h)for key in (0,1)]
    score=(a[0]+b[0])/np.hypot(a[1],b[1])
    t=math.sqrt(2*math.log(20))
    return dict(R=R,cap=cap,h=h,score=score.tolist(),min_score=score.min(),passes=bool(t<score.min()),
        parts=[[c.tolist()for c in row]for row in (a,b)])
if __name__=='__main__':print(json.dumps([run(R,150,.25)for R in [4,6]]))
