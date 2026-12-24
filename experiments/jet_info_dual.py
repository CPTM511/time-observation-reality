"""Paired primal and dual information certificates. Position ellipsoid and track vertices in one dimension."""
from jet_information import *
import clarabel
import scipy.sparse as sp
def info(P):
    return float((xlogy(P,P)-xlogy(P,P.mean(0))).sum()/len(P))
def solve(n,objective,blocks):
    st=clarabel.DefaultSettings();st.verbose=False
    st.max_iter=500;st.tol_feas=st.tol_gap_abs=st.tol_gap_rel=2e-11
    A=np.vstack([np.array(v) for v,c in blocks])
    assert A.shape[1]==n+1
    so=clarabel.DefaultSolver(sp.csc_matrix((n,n)),objective[:n],sp.csc_matrix(-A[:,:n]),A[:,n],
               [c for v,c in blocks],st).solve()
    return np.r_[so.x,1],str(so.status)
def loss(P,W):return float(np.linalg.norm(np.linalg.solve(L,(P*W).sum(1)-X)))
def planar(deg,shape='slowing',pc=.95):
    r=budget(deg,40.7,pc)
    cap=r['cap'];v=DAY*cap
    if shape=='slowing':W=np.minimum(DAY[:,None],np.r_[0.,DAY][None,:])*cap
    elif shape=='constant':W=np.column_stack((DAY*0,DAY))*cap
    else:W=np.array([np.cumsum(np.diff(np.r_[0,DAY])*q)*cap for q in itertools.product([0.,1.],repeat=3)]).T
    if r[shape]['feasible']:return dict(deg=deg,pc=pc,kind=shape,bits=[0.,0.])
    assert r['varying']['feasible']
    d,m=W.shape
    R=math.sqrt(chi2.ppf(pc,d));A=clarabel.ExponentialConeT;N=clarabel.NonnegativeConeT
    Soc=clarabel.SecondOrderConeT
    # Dual affine per-epoch scores with log-sum-exp <=0 at each trajectory.
    n=2*d+1+d*m
    I=np.eye(n+1)
    a,b=I[:d],I[d:2*d];u=I[2*d];t=I[2*d+1:n].reshape(d,m,n+1);one=I[-1]
    blocks=[(np.vstack([u,L.T@b]),Soc(d+1)),(one-t.mean(0),N(m))]
    for i in range(d):
        for j in range(m):blocks.append(([a[i]+W[i,j]*b[i],one,t[i,j]],A()))
    goal=-(a.mean(0)+(X@b-R*u)/d)
    out,st1=solve(n,goal,blocks)
    b=b@out;a=a@out
    adjustment=math.log(np.exp(a[:,None]+b[:,None]*W).mean(0).max())+1.e-10
    a=a-adjustment
    assert np.max(np.exp(a[:,None]+b[:,None]*W).mean(0))<=1
    lb=(a.mean()+(b@X-R*np.linalg.norm(L.T@b))/d)/math.log(2)
    # Primal: p log(p/q) <= t via the exponential cone (-t,p,q); q the row mean.
    n=2*m*d;I=np.eye(n+1)
    p=I[:m*d].reshape(d,m,n+1);e=I[m*d:n].reshape(d,m,n+1)
    one=I[-1];q=p.mean(0)
    z=np.linalg.solve(L,(W[:,:,None]*p).sum(1)-X[:,None]*one)
    blocks=[(one-p.sum(1),clarabel.ZeroConeT(d)),(np.vstack([R*one,z]),Soc(d+1))]
    for i in range(d):
        for j in range(m):blocks.append(([-e[i,j],p[i,j],q[j]],A()))
    out,st2=solve(n,e.sum((0,1))/d,blocks)
    P=np.maximum(0,p@out);P/=P.sum(1)[:,None]
    safe=np.zeros_like(P)
    U=np.array(r['varying']['closest'])/v
    safe[:,0]=1-U;safe[:,-1]=U
    assert min(safe.ravel())>=-1e-9
    safe=np.maximum(safe,0);safe/=safe.sum(1)[:,None]
    assert loss(safe,W)<R
    if loss(P,W)>=R-1e-9:
        delta=(loss(P,W)-R+2.e-9)/(loss(P,W)-loss(safe,W))
        P=(1-delta)*P+delta*safe
    assert loss(P,W)<R and min(P.ravel())>=0 and max(abs(P.sum(1)-1))<1.e-10
    ub=info(P)/math.log(2)
    assert lb<=ub+1e-11
    return dict(deg=deg,kind=shape,pc=pc,status=[st1,st2],bits=[max(0.,lb),ub],relative=[a.tolist(),b.tolist()],
           positions=(W*P).sum(1).tolist(),P=P.tolist(),W=W.tolist(),chi=loss(P,W)**2)
def main():
    return [planar(d,w,p)for d,w,p in [(15,'constant',.95),(25,'constant',.95),(25,'slowing',.95),(25,'varying',.95),(15,'slowing',.95),(20,'slowing',.95),(25,'slowing',.975)]]
if __name__=='__main__':print(json.dumps(main()))
