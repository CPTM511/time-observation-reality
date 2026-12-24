"""Time sampling: distinguish two specified controls, or a drive vs its
physical reverse. Original models only, no experimental trajectories.
KL measured in nats. Frames of one path are correlated observations."""
from protocol import *
from scipy.linalg import eigvalsh
from math import asin,sin,cos,log,ceil
from functools import lru_cache
def controls(Q,T,r):
    s1=sqrt(1-Q)-1;s2=sqrt(1+Q)-1;w=asin(Q)
    def kv(t,g):
        a,b=1+s1*t,1+s2*t
        d=r*r*g;det=(a*b)**2-d*d
        u=1-a*s1/T;v=1-b*s2/T
        k=(b*b*u-d*v)/det;l=(a*a*v-d*u)/det
        return k,l,(s1*a+s2*b)-T*(1-r*r)*(k+l)*g
    z=solve_ivp(lambda t,g:[kv(t,g[0])[2]],[0,1],[0],method='DOP853',max_step=.025,
                dense_output=True,rtol=2e-13,atol=2e-15)
    assert z.success
    def ks(t,typ):
        if typ=='straight':
            return np.array(kv(t,z.sol(t)[0])[:2])
        if typ=='sine':
            q=sin(w*t);d=w*cos(w*t)/(2*T)
            return np.array([(1+d)/(1-q),(1-d)/(1+q)])
        if typ=='cubic':
            return np.array(control(t,1/(1-Q),1/T)[:2])
        raise ValueError(typ)
    return ks,r*z.y[0,-1]
def sample(Q,T,r,kinds,reverse,N):
    M=np.array([[1.,r],[r,1.]])
    ks,off=controls(Q,T,r)
    V=np.diag([1-Q,1+Q])if reverse else np.eye(2)
    def deriv(s,z):
        t=1-s if reverse else s
        k=ks(t,kinds[0]);F=-T*M*k
        a,U=z[:8].reshape(2,2,2)
        W=F@a;D=W+W.T+2*T*M
        delta=np.diag(k-ks(t,kinds[1]))
        return np.r_[D.ravel(),(F@U).ravel(),
              T*np.trace(a@delta@M@delta)/4,-.5*k@np.diag(D)]
    z=solve_ivp(deriv,[0,1],np.r_[V.ravel(),np.eye(2).ravel(),0.,0.],method='DOP853',
                t_eval=np.linspace(0,1,N+1),rtol=1.2e-13,atol=1.5e-15,max_step=.009)
    assert z.success
    Vs=z.y[:4].T.reshape(N+1,2,2);Us=z.y[4:8].T.reshape(N+1,2,2)
    ep=z.y[-1,-1]+.5*log(np.linalg.det(Vs[-1])/np.linalg.det(V))
    if not reverse:
        cross=off if kinds[0]=='straight'else 0.
        assert np.max(abs(Vs[-1]-[[1-Q,cross],[cross,1+Q]]))<2.e-11
    # For j>=i: Cov(X_j,X_i)=U_j U_i^{-1}V_i.
    L=Us[:,None]@np.linalg.solve(Us,Vs)[None,:]
    C=np.where(np.tri(N+1,dtype=bool)[:,:,None,None],L,L.transpose(1,0,3,2))
    if reverse:C=C[::-1,::-1]
    C=C.transpose(0,2,1,3).reshape(2*N+2,2*N+2)
    return (C+C.T)/2,z.y[-2,-1],ep
def dist(A,B):
    # generalized eigenvalues of the alternative B vs null A
    lam=eigvalsh(B,A);assert lam.min()>0
    q=lam-1;u=1/lam-1
    d1=.5*np.sum(q-np.log1p(q))
    d0=.5*np.sum(u-np.log1p(u))
    ab=.5*np.sum(np.log1p(q/2)-np.log1p(q)/2)
    assert ab>=0
    return float(d0),float(d1),float(ab)
def trial(kind,r,N=128):
    assert N>=16 and (N&(N-1))==0
    Q=2/7;T=1/4.19
    if kind=='control':a,b='sine','straight'
    else:a=b=kind
    A,D0,ep=sample(Q,T,r,(a,b),False,N)
    B,D1,eprev=sample(Q,T,r,(b,a),kind!='control',N)
    if kind!='control':
        D0=ep
        D1=eprev+.5*(np.trace(B[:2,:2])-2-np.linalg.slogdet(B[:2,:2])[1])
    full=[D0,D1]
    # disallow marginal KL in excess of the continuous process
    kk=[('end',[N]),('middle',[N//2]),('both_ends',[0,N]),('triple',[0,N//2,N])]
    for nc in [4,8,16,32,64,128,256]:
        if nc<=N:kk.append(('grid',list(range(0,N+1,N//nc))))
    rows=[]
    tpre={}
    for label,time in kk:
        for axis in [(0,1),(0,),(1,)]:
            jj=[2*s+j for s in time for j in axis]
            sub=np.ix_(jj,jj)
            v=dist(A[sub],B[sub])
            assert all(x<y+1.e-10 for x,y in zip(v,full)),[v,full]
            if label=='grid':
                if axis in tpre:assert all(x+1.e-13>=y for x,y in zip(v,tpre[axis]))
                tpre[axis]=v
            m1=.95*log(.95/.1)+.05*log(.05/.9)
            m2=.9*log(.9/.05)+.1*log(.1/.95)
            # necessary by KL, sufficient using square-root likelihood ratios
            lower=max(m1/v[0],m2/v[1]) if min(v[:2])>1.e-16 else ''
            upper=ceil(-.5*log(.05*.1)/v[2]) if v[2]>1.e-16 else ''
            rows.append([kind,r,label,len(time),''.join('xy'[i]for i in axis),
                    *v,D0,D1,v[0]/D0,v[1]/D1,lower,upper])
    return rows
def run():
    rows=[]
    for kind in ['control','sine','cubic']:
        for r in [0.,.001,.1,.49,.9]:rows.extend(trial(kind,r))
    save('trajectory','task r design frames channels KL0 KL1 neg_log_affinity path_KL0 path_KL1 share0 share1 n_lower n_upper',rows)
if __name__=='__main__':run()
