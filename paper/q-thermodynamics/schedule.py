"""Which frames retain the most forward/reverse path distinction?
Gaussian drift throughout. Entropy loss numerical identity checked with
a second method. Interpolation constructs the time mesh only."""
from protocol import *
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from math import asin,sin,cos
from path_test import sample,dist
def logs(C):
    h,g=np.linalg.slogdet(C)
    assert np.all(h==1)
    return g
def control_rate(s,Q,T,name):
    if name=='cubic':
        a=Q/(1-Q)
        A=1+a*s*s*(3-2*s);d=6*a*s*(1-s);h=6*a*(1-2*s)
        u=d/(2*T*A);du=(h*A-d*d)/(2*T*A*A)
        k=A+u;l=(A-u)/(2*A-1)
        return np.array([k,l]),np.array([d+du,(d-du-2*l*d)/(2*A-1)])
    assert name=='sine'
    w=asin(Q);q=sin(w*s)
    d=w*cos(w*s);h=-w*w*q
    k=(1+d/(2*T))/(1-q);l=(1-d/(2*T))/(1+q)
    return np.array([k,l]),np.array([(h/(2*T)+d*k)/(1-q),-(h/(2*T)+d*l)/(1+q)])
class Law:
    def __init__(self,r,name,T=1/4.19,Q=2/7):
        self.Q=Q;self.T=T;self.r=r;self.name=name
        M=np.array([[1.,r],[r,1.]])
        V=np.diag([1-Q,1+Q]);F=np.linalg.inv(V)
        self.M=M
        a=self.forward(False);b=self.forward(True);self.sol=[a,b]
        self.EP=a.y[-1,-1]+.5*logs(V)
        def rk(s,y):
            k,dk=control_rate(s,Q,T,name);A=-T*M*k;R=y[:4].reshape(2,2)
            dR=-(A.T@R+R@A)+2*T*R@M@R-np.diag(dk)/2
            return np.r_[dR.ravel(),T*np.trace(M@R)]
        self.solve=solve_ivp(rk,[1,0],np.r_[.5*(F-np.diag(control_rate(1,Q,T,name)[0])).ravel(),0],
                          rtol=2.e-13,atol=2.e-15,max_step=.008,method='DOP853',dense_output=True)
        assert self.solve.success
        z=self.solve.y[:,-1]
        Prec=(np.eye(2)+np.diag(control_rate(0,Q,T,name)[0]))/2+z[:4].reshape(2,2)
        self.Bloss=-(-.25*logs(V)+z[4]-.5*logs(Prec))
        def half(s,y):
            k=control_rate(s,Q,T,name)[0];A=-T*M*k
            drift=A-2*T*M@self.solve.sol(s)[:4].reshape(2,2)
            h=drift@y.reshape(2,2)
            return (h+h.T+2*T*M).ravel()
        h=solve_ivp(half,[0,1],np.linalg.inv(Prec).ravel(),rtol=2.e-13,atol=2.e-15,
                    max_step=.008,method='DOP853',dense_output=True)
        assert h.success
        self.sol.append(h)
        z=np.linspace(0,1,12001)
        deriv=np.array([control_rate(s,Q,T,name)[1]for s in z])
        self.gen=[];self.limit=[];self.minw=[]
        for j,fac in [(0,12),(2,48)]:
            Ct=self.sol[j].sol(z)[:4].T.reshape(len(z),2,2)
            w=T*np.einsum('ni,ij,nj,nji->n',deriv,M,deriv,Ct)
            assert min(w)>0.
            cd=cumulative_simpson(w**(1/3),x=z,initial=0.)
            self.gen.append(PchipInterpolator(cd/cd[-1],z))
            self.limit.append([cumulative_simpson(w,x=z)[-1]/fac,cd[-1]**3/fac])
            self.minw.append(w.min())
    def forward(self,reverse):
        def rhs(s,y):
            V,U=y[:8].reshape(2,2,2)
            k=control_rate(1-s if reverse else s,self.Q,self.T,self.name)[0]
            A=-self.T*self.M*k
            D=A@V;dV=D+D.T+2*self.T*self.M
            return np.r_[dV.ravel(),(A@U).ravel(),-.5*k@np.diag(dV)]
        V=np.diag([1-self.Q,1+self.Q])if reverse else np.eye(2)
        a=solve_ivp(rhs,[0,1],np.r_[V.ravel(),np.eye(2).ravel(),0],
                dense_output=True,max_step=.008,method='DOP853',rtol=1.5e-13,atol=1.e-15)
        assert a.success
        return a
    def blocks(self,grid,j):
        a=self.sol[j].sol(1-grid if j else grid)[:8].T.reshape(-1,2,2,2)
        V=a[:,0];U=a[:,1]
        trans=U[1:]@np.linalg.inv(U[:-1])
        if j:
            trans=V[1:]@np.linalg.inv(trans).transpose(0,2,1)@np.linalg.inv(V[:-1])
        h=V[1:]-trans@V[:-1]@trans.transpose(0,2,1)
        noise=.5*(h+h.transpose(0,2,1))
        Prec=np.linalg.inv(noise)
        G=np.zeros_like(V)
        G[0]=np.linalg.inv(V[0])
        W=Prec@trans
        G[1:]+=Prec;G[:-1]+=trans.transpose(0,2,1)@W
        return V,trans,noise,Prec,G,-W,-logs(V[0])-sum(logs(noise))
    def measure(self,grid):
        v,A,q,q1,P,L,p=self.blocks(grid,0)
        w,B,r,r1,R,H,b=self.blocks(grid,1)
        # Gaussian KL of initial plus expected transition KLs
        D=A-B
        mat=(q-r+D@v[:-1]@D.transpose(0,2,1))@r1
        kl=(p-b+np.trace(v[0]@np.linalg.inv(w[0]))-2+np.trace(mat,axis1=1,axis2=2).sum())/2
        J=(P+R)/2;Off=(L+H)/2
        # block elimination, determinant of the mean of the two precision matrices
        for u in range(1,len(grid)):
            J[u]-=Off[u-1]@np.linalg.solve(J[u-1],Off[u-1].T)
        loss=sum(logs(J))/2-(p+b)/4
        return kl,loss
def main():
    out=[];gridrows=[];checks=[];rates=[]
    for name in ['sine','cubic']:
        for r in [0.,.49,.9]:
            a=Law(r,name)
            for j in range(2):
                l,h=a.limit[j]
                rates.append([name,r,j,a.EP,a.Bloss,l,h,h/l,a.minw[j]])
            for n in [2,4,8,16,32,64,128,256,512]:
                u=np.linspace(0,1,n+1)
                for label,g in enumerate([u,a.gen[0](u),a.gen[1](u)]):
                    g[0]=0.;g[-1]=1.
                    kl,H=a.measure(g)
                    assert a.EP>kl>0 and a.Bloss>H>0
                    row=[name,r,n,label,kl,H,a.EP-kl,a.Bloss-H,n*n*(a.EP-kl),n*n*(a.Bloss-H)]
                    out.append(row)
                    if n==16:
                        gridrows.extend([[name,r,n,label,i,s]for i,s in enumerate(g)])
                    if label==0 and n in [4,16,64]:
                        X=sample(a.Q,a.T,r,(name,name),False,n)[0]
                        Y=sample(a.Q,a.T,r,(name,name),True,n)[0]
                        d,_,b=dist(X,Y)
                        checks.append([name,r,n,d,kl,b,H,max(abs(d-kl),abs(H-b))])
    save('time_coeff','law r type EP full_neglogB uniform best ratio min_w',rates)
    save('time_grids','law r n grid i s',gridrows)
    save('time_loss','law r n grid KL neglogB loss_kl loss_b rescaled_kl rescaled_b',out)
    save('time_cross','law r n kl_direct kl_step logB_direct logB_step residual',checks)
    print(max(x[-1]for x in checks))
if __name__=='__main__':main()
