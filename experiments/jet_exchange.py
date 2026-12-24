"""Known fixed total flux and known noise. Primal and Fourier dual bounds on Gaussian minimax power.
Design-only alternatives.
"""
from jet_nearest import *
from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
from math import sqrt

class Epoch:
    def __init__(self,key,R,H,corner=0):
        self.R,self.H=R,H
        a,(K,y,w)=data(key)
        self.t,self.amp,self.se=plan(key,corner)
        self.sq=(self.amp/self.se)**2
        self.y=y*np.exp(-1j*(K@center))/self.amp
        self.w=w/w.sum()
        self.K=K.copy()
        if key==0:self.K[:,0]*=-1
        self.f=np.exp(1j*(self.K@self.t))
        theta=(norm(center)+math.hypot(R,H))*mas
        self.phase_bound=theta**2*2*math.pi*abs(a['ww'])
        x,h=np.meshgrid(np.linspace(-R,R,9),np.linspace(-H,H,5))
        self.V=np.empty((0,len(w)),complex)
        self.G=np.empty((0,0));self.q=np.empty(0)
        self.P=np.empty((0,2))
        self.extend(np.vstack([np.stack((x.ravel(),h.ravel()),1),self.t]))
    def extend(self,N):
        # Keep only distinct columns.
        good={tuple(np.round(t,10)):t for t in N}
        for t in self.P:good.pop(tuple(np.round(t,10)),None)
        if not good:return
        N=np.array(list(good.values()))
        V=np.exp(1j*N@self.K.T)
        g=(V@(self.w*self.f.conj())).real
        m=len(N)
        new=np.empty((len(N),len(self.P)+m))
        new[:,:len(self.P)]=((V*self.w)@self.V.conj().T).real
        new[:,len(self.P):]=((V*self.w)@V.conj().T).real
        self.G=np.block([[self.G,new[:,:-m].T],[new]])
        self.q=np.r_[self.q,g]
        self.V=np.vstack([self.V,V]);self.P=np.vstack((self.P,N))
    def residual(self,u):
        u=np.maximum(0,u)
        self.wt=u;self.mu=u@self.P
        self.r=self.f-u@self.V
        self.ds=self.sq*float(abs(self.r)**2@self.w)
        self.L=self.sq*self.r.conj()*self.w
    def trend(self,b):
        self.A=b
        self.q0=float((self.L@self.f).real)
        self.obs=(self.L@self.y).real
        self.bias=float(abs(self.L)@self.phase_bound)
        self.errvec=np.array([abs(self.L)@self.K[:,j]**2 for j in [0,1]])
    def survey(self,h):
        x=np.linspace(-self.R,self.R,2*math.ceil(self.R/h)+1)
        v=np.linspace(-self.H,self.H,2*math.ceil(self.H/h)+1)
        A=np.zeros((len(x),len(v)))
        for j in range(0,len(self.L),4096):
            sl=slice(j,j+4096)
            Cx=np.exp(1j*np.outer(x,self.K[sl,0]))*self.L[sl][None,:]
            Cy=np.exp(1j*np.outer(self.K[sl,1],v))
            A+=(Cx@Cy).real
        A-=self.A*x[:,None]
        gap=1e-9+self.errvec@np.array([(x[1]-x[0])**2,(v[1]-v[0])**2])/8
        return x,v,A,gap
    def expand(self):
        x,v,T,_=self.survey(.25)
        mask=(T>=maximum_filter(T,3))&(T>=T.max()-.25*float(self.errvec.sum())/4-.15)
        cand=[]
        def fg(t):
            a=self.L*np.exp(1j*(self.K@t))
            return self.A*t[0]-a.real.sum(),a.imag@self.K+[self.A,0.]
        for i,j in zip(*np.nonzero(mask)):
            ans=minimize(fg,[x[i],v[j]],jac=True,method='L-BFGS-B',bounds=[(-self.R,self.R),(-self.H,self.H)],options={'ftol':1e-13})
            cand.append((float(-ans.fun),ans.x))
        g0=max(a for a,t in cand)
        add=[t for a,t in cand if a>=g0-.1]
        return g0,add
    def bound(self,h=.0625):
        # interval enclosure by tensor linear interpolation, bisect possible maximisers
        x,v,T,err=self.survey(h)
        lower=T.max()
        a=np.maximum.reduce([T[:-1,:-1],T[1:,:-1],T[:-1,1:],T[1:,1:]])
        i,j=np.nonzero(a+err>lower)
        X=x[i];Y=v[j];dx=x[1]-x[0];dy=v[1]-v[0]
        for it in range(5):
            if err<4.e-5 or not len(X):break
            dx/=2;dy/=2;err=err/4+1e-9
            Z=np.stack((np.repeat(X,9)+np.tile(np.repeat([0,dx,2*dx],3),len(X)),
                        np.repeat(Y,9)+np.tile([0,dy,2*dy],3*len(X))),1)
            P,jj=np.unique(np.round(Z,11),axis=0,return_inverse=True)
            E=np.empty(len(P))
            for i in range(0,len(P),40):
                q=P[i:i+40]
                E[i:i+40]=(np.exp(1j*q@self.K.T)@self.L).real-self.A*q[:,0]
            lower=max(float(E.max()),lower)
            t=E[jj].reshape(-1,3,3)
            m=np.maximum.reduce([t[:,:-1,:-1],t[:,1:,:-1],t[:,:-1,1:],t[:,1:,1:]])
            idx,j,k=np.nonzero(m+err+1.e-9>=lower)
            X=X[idx]+j*dx;Y=Y[idx]+k*dy
        # roundoff cushion well above last-decimal gridding
        return lower+err+3e-7
def solve_proj(E,d):
    ns=[len(a.P)for a in E];n=sum(ns)
    m=max(a.sq for a in E)
    G=sp.block_diag([sp.csc_matrix(np.triu(a.G*a.sq/m+np.eye(len(a.P))*1e-11)) for a in E],format='csc')
    k=np.concatenate([-a.q*a.sq/m for a in E])
    B=sp.block_diag([sp.csc_matrix(np.ones((1,l)))for l in ns])
    A=sp.vstack([B,-sp.eye(n),sp.csc_matrix(np.concatenate([a.P[:,0]for a in E])[None,:])],format='csc')
    b=np.r_[1.,1.,np.zeros(n),d]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.tol_gap_abs=1e-10;opts.tol_gap_rel=1e-10;opts.max_iter=200
    sol=clarabel.DefaultSolver(G,k,A,b,[clarabel.ZeroConeT(2),clarabel.NonnegativeConeT(n+1)],opts).solve()
    u=[np.maximum(c,0.) for c in np.split(sol.x,[ns[0]])]
    for a,t in zip(E,u):
        t[t<2.e-8]=0.
        t/=t.sum()
    gap=sum(t@a.P[:,0]for a,t in zip(E,u))-d
    if gap>=-1e-9:
        eps=(gap+2e-9)/(gap+d+2*E[0].R)
        for t in u:t*=1-eps;t[0]+=eps
    for a,t in zip(E,u):
        assert np.min(t)>=0 and abs(t.sum()-1)<1e-12
        a.residual(t)
        a.trend(max(0.,sol.z[-1]*m))
    assert sum(a.mu[0]for a in E)<d
    return max(0.,m*sol.z[-1]),str(sol.status)
def runone(R,H,d,corner=0):
    E=[Epoch(i,R,H,corner) for i in [0,1]]
    dg=[]
    for j in range(14):
        b,status=solve_proj(E,d)
        D=sqrt(sum(a.ds for a in E))
        B=[a.expand() for a in E]
        dd=(sum(a.q0-h for a,(h,_) in zip(E,B))-b*d)/D
        dg.append([D,dd,status])
        if D-dd<.00012 or j==13:break
        for a,(_,z)in zip(E,B):a.extend(z)
    upper=[a.bound()for a in E]
    # flat-sky phase cosine coordinates. Bound separate for other phase terms, if retained.
    cut=sum(upper)+b*d
    lower=(sum(a.q0 for a in E)-cut)/D
    bias=sum(a.bias for a in E)/D
    observed=(sum(a.obs for a in E)-cut)/D
    def epoch(a):
        q=a.wt>0
        return dict(target=[*a.t,a.amp,a.se],mean=a.mu.tolist(),points=np.column_stack((a.P[q],a.wt[q])).tolist())
    assert lower<=D+1e-7
    return dict(R=R,H=H,cap=d,corner=corner,trace=dg,upper=upper,slope=b,bias=bias,
        D=[lower,D],power=ndtr(np.array([lower,D])-ndtri(.95)).tolist(),z_continuum=observed,epochs=[epoch(a)for a in E])
if __name__=='__main__':
    print(json.dumps([runone(R,H,d) for R,H,d in [(4,2,0),(4,2,.5),(4,2,1),(6,3,0),(6,3,1),(3,1.5,0)]]))
