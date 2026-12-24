"""Sharp small-displacement limit with an endpoint covariance tolerance.
1. solve the limiting quadratic problem analytically
2. independently minimize on linear finite elements
3. realize the coefficient by controls in the full nonlinear equations.
T=time, r=mobility coupling, Q=variance change, y=terminal c/(rQ^2)."""
from protocol import *
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from math import sin,cos,sinh,cosh,tanh,asin
from flint import arb,ctx
class Limit:
    def __init__(self,T,r):
        self.T=T;self.r=r
        m=1-r*r;b=2*T*m;n=2*T*sqrt(m)
        h=tanh(n/2)/n;j=(1-2*h)/n**2;i=1/(2*n*tanh(n/2))-1/n**2
        self.m=m;self.b=b;self.n=n
        self.a=(1/b+h)/j
        self.v0=-m/4*(1/12-i)
        self.D=n/tanh(n)+b+(1/b+h)**2/j
        self.l=(1+r*r)/b+.5+b*i
        self.y0=self.l/(2*self.D)
    def cost(self,y):return self.v0+y*(self.D*y-self.l)
    def g(self,s,y,z=0.):
        x=s-.5;n=self.n
        h=sinh(n/2);k=cosh(n/2)
        psi=(1-cosh(n*x)/k)/n**2
        phi=(x-sinh(n*x)/(2*h))/n**2
        dpsi=-sinh(n*x)/(n*k)
        dphi=(1-n*cosh(n*x)/(2*h))/n**2
        return (self.b*phi/2+y*(sinh(n*s)/sinh(n)-self.a*psi)+z*s*(1-s),
                self.b*dphi/2+y*(n*cosh(n*s)/sinh(n)-self.a*dpsi)+z*(1-2*s))
    def check_cost(self,y):
        # Integrate the unsimplified action in p,g by the differential constraint
        def rhs(s,u):
            p=u[0];g,dg=self.g(s,y);dp=dg+self.b*g;v=self.r**2
            h=(dp**2-2*v*dp*dg+v*dg**2)/(1-v)+p+v*g
            return [dp,h]
        sol=solve_ivp(rhs,[0,1],[0,0],rtol=1.e-12,atol=1.e-15,method='DOP853',max_step=.025)
        assert sol.success
        p,h=sol.y[:,-1]
        return max(abs(p),abs(h-self.cost(y)))
    def elements(self,N,y):
        # one finite element per interval. Fixed endpoints. One integral
        # constraint, linear forcing integrated exactly by the mass matrix.
        x=np.linspace(0,1,N+1);w=1./N
        f=np.ones(N+1);f[[0,N]]=.5
        M=diags([np.ones(N),4*f,np.ones(N)],[-1,0,1],format='csc')*(w/6)
        A=diags([-np.ones(N),2*f,-np.ones(N)],[-1,0,1],format='csc')/w+self.n**2*M
        d=M@(1+self.r**2+self.b*(1-x))
        q=w*f
        a=A[1:N,1:N]
        rhs=-.5*d[1:N]-A[1:N,N].toarray().ravel()*y
        p,j=spsolve(a,np.column_stack([rhs,q[1:N]])).T
        lam=(-y/self.b-y*q[-1]-q[1:N]@p)/(q[1:N]@j)
        g=np.r_[0.,p+lam*j,y]
        val=g@(A@g)+d@g+self.b*y*y
        assert abs(g@q+y/self.b)<2.e-12
        return val
    def real(self,Q,y,log=False):
        T=self.T;R=self.r**2;theta=asin(Q)
        def law(s,P,z):
            # P=p/Q^2, G=g/Q^2, k actual stiffness with physical duration T
            q=sin(theta*s);v=theta*cos(theta*s)
            G,dG=self.g(s,y,z)
            V=1+Q*Q*P;W=V-R*Q*Q*G;D=V**2-q*q-(R*Q*Q*G)**2
            dp=(D*dG+self.m*G*(2*T*W+q*v))/(D+self.m*Q*Q*G*W)
            da=Q*Q*dp-v;db=Q*Q*dp+v
            u=1-da/(2*T);j=1-db/(2*T)
            k=(u*(V+q)-j*R*Q*Q*G)/D;h=(j*(V-q)-u*R*Q*Q*G)/D
            return dp,k,h,V-q,V+q,self.r*Q*Q*G,q,v,G,da,db
        def end(z,dense=False):
            sol=solve_ivp(lambda s,u:[law(s,u[0],z)[0]],[0,1],[0],
                    dense_output=dense,method='DOP853',max_step=.04,
                    rtol=1.e-12,atol=2.e-15)
            assert sol.success
            return sol
        def f(z):return end(z).y[0,-1]
        z=brentq(f,-.1,.1,xtol=1e-14)
        sol=end(z,True)
        def path(s):
            P=sol.sol(s)[0]
            dp,k,h,a,b,c,q,v,G,da,db=law(s,P,z)
            # exact remainder avoids subtracting large nearly equal actions
            # in the integrated results.
            L=np.linalg.inv([[a,c],[c,b]])-np.diag([k,h])
            D=(T*L-np.diag([-v/(2*(1-q)),v/(2*(1+q))]))/Q**2
            m=np.array([[1,self.r],[self.r,1]])
            act=(theta/Q)**2*(P+R*G)+2*np.trace(D@m@D@np.array([[a,c],[c,b]]))
            return a,b,c,k,h,act,T*T*np.trace(L@m@L@np.array([[a,c],[c,b]]))
        grid=np.linspace(0,1,121);sample=np.array([path(s)for s in grid])
        val=quad(lambda s:path(s)[5],0,1,epsabs=5e-11,epsrel=5.e-9)[0]
        EP=T**-1*(theta**2/2+Q**4*val/2)
        def ode(s,X):
            a,b,c,heat=X;_,k,h,*_=law(s,sol.sol(s)[0],z)
            da=T*(2-2*k*a-2*self.r*h*c)
            db=T*(2-2*h*b-2*self.r*k*c)
            dc=T*(self.r*(2-k*a-h*b)-(k+h)*c)
            return da,db,dc,-.5*(k*da+h*db)
        X=solve_ivp(ode,[0,1],[1,1,0,0],max_step=.04,method='DOP853',
                  rtol=1.5e-13,atol=2.e-15,t_eval=grid)
        assert X.success
        alt=X.y[3,-1]+.5*np.log(1-Q**2-(self.r*Q**2*y)**2)
        err=max(abs(alt-EP),np.max(abs(X.y[:3].T-sample[:,:3])),
            abs(X.y[2,-1]-self.r*Q**2*y),abs(sol.y[0,-1]))
        assert err<1e-10
        return [T,self.r,Q,y,z,self.cost(y),val,abs(val-self.cost(y)),EP,
            float(sample[:,3:5].min()),float(sample[:,3:5].max()),err]
def validation():
    ctx.prec=160
    audit=[]
    for t in [arb(100)/419,arb(1)/2,arb(1),arb(2),arb(5),arb(10)]:
        for r in [arb(0),arb(1)/1000,arb(49)/100,arb(9)/10]:
            m=1-r*r;b=2*t*m;n=2*t*m.sqrt()
            h=(n/2).tanh()/n;J=(1-2*h)/n**2;I=1/(2*n*(n/2).tanh())-1/n**2
            D=n/n.tanh()+(1/b+h)**2/J+b;d=(1+r*r)/b+arb(1)/2+b*I
            y=d/(2*D);F=-m/4*(arb(1)/12-I)
            v=F-d*d/(4*D)
            assert F<0 and F>-arb(1)/48 and y>0
            if r==0:
                alt=((1+(-b).exp())/b-2*(1-(-b).exp())/b**2)/4
                assert (v+arb(1)/48).contains(0)and (y-alt).contains(0)
            assert v.rad()<arb('1e-32')
            audit.append([float(t),float(r),*[w.str(27)for w in [F,D,d,y,v]]])
    save('quartic_certificate','T r F0 D ell y_unbounded F_min',audit)
def run():
    validation();els=[];run=[]
    for T in [1/4.19,.5,1,2.,5.]:
        for r in [0.,.001,.49,.9]:
            obj=Limit(T,r)
            for y in [0.,obj.y0*.5,obj.y0]:
                h=obj.check_cost(y)
                N=64
                aux=[obj.elements(n,y)-obj.cost(y)for n in [N,4*N,16*N]]
                assert h<2e-12 and aux[0]>aux[1]>aux[2]>0.
                els.append([T,r,y,obj.cost(y),h,*aux])
                for Q in [.1,.05,.02,.01]:
                    row=obj.real(Q,y)
                    assert row[-3]>0 and row[-2]<2.5
                    run.append(row)
                if T==1/4.19:
                    row=obj.real(2/7,y);run.append(row)
    save('quartic_elements','T r y limit residual err64 err256 err1024',els)
    save('quartic','T r Q y adjust limit normalized diff EP sample_min_k sample_max_k err',run)
    print('element errors',np.max(np.array(els)[:,4:],axis=0))
    print('forward error',max(x[-1]for x in run))
if __name__=='__main__':run()
