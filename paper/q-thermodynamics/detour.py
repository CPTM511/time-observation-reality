"""Do transient correlations reduce entropy production with diagonal controls?
Track the exact endpoint by choosing a scalar moment; compare derivative
at zero deformation to both signs of the finite perturbation, then
integrate the uncontrolled three covariance equations with the controls.
Numbers below are checks on an analytic strict inequality, not interval bounds."""
from protocol import *
from math import sin,cos,asin,pi
def bumps(s,z,T):
    return (sin(pi*s)**2*(2*s-1+z),
            (pi*sin(2*pi*s)*(2*s-1+z)+2*sin(pi*s)**2)/T)
class Motion:
    def __init__(self,Q,T,r):
        self.Q=Q;self.T=T;self.om=asin(Q)/T;self.r=r;self.m=1-r*r
        self.baseline=self.om**2*T/2
        def a(t):
            q=sin(self.om*t)
            return self.m*(2+q*self.om*cos(self.om*t))/(1-q*q)
        def moment(z,mode):
            return quad(lambda t:bumps(t/T,z,T)[0]*(a(t) if mode==0
              else 1+r*r+(T-t)*a(t)),0,T,epsabs=2.e-14)[0]
        self.z0=brentq(lambda z:moment(z,0),-1,1,xtol=1e-15)
        self.diff=self.om**2*moment(self.z0,1)/2
        assert self.diff<0
    def controls(self,t,P,u,z):
        T=self.T;R=self.r**2;w=self.om
        q=sin(w*t);dq=w*cos(w*t)
        g,dg=bumps(t/T,z,T);g*=u;dg*=u
        V=1+P;W=V-R*g;D=V*V-q*q-(R*g)**2
        dp=(D*dg+self.m*g*(2*W+q*dq))/(D+self.m*g*W)
        ak=1-(dp-dq)/2;ah=1-(dp+dq)/2
        k=(ak*(V+q)-ah*R*g)/D;h=(ah*(V-q)-ak*R*g)/D
        a,b,c=V-q,V+q,self.r*g
        sig=2*W/(a*b-c*c)-2*(k+h)+k*k*a+h*h*b+2*k*h*R*g
        return dp,sig,k,h,a,b,c
    def shoot(self,u,z,dense=False):
        sol=solve_ivp(lambda t,y:self.controls(t,y[0],u,z)[:2],[0,self.T],[0,0],
                      rtol=8.e-13,atol=1.e-15,max_step=self.T/14,method='DOP853',dense_output=dense)
        assert sol.success
        return sol
    def run(self,u,trace=False):
        t=self.T;r=self.r
        if u:
            z=brentq(lambda z:self.shoot(u,z).y[0,-1]/u,-.85,.85,xtol=2.e-14)
        else:z=self.z0
        sol=self.shoot(u,z,True)
        def control(t):
            return self.controls(t,sol.sol(t)[0],u,z)
        def rhs(t,y):
            a,b,c=y[:3];k,l=control(t)[2:4]
            tr=(a+b-2*r*c)/(a*b-c*c)
            ep=tr-2*(k+l)+k*k*a+l*l*b+2*r*k*l*c
            da=2-2*k*a-2*r*l*c;db=2-2*l*b-2*r*k*c
            return [da,db,r*(2-k*a-l*b)-(k+l)*c,ep,-(k*da+l*db)/2]
        grid=np.linspace(0,t,301)
        law=solve_ivp(rhs,[0,t],[1,1,0,0,0],rtol=1.2e-12,atol=1.e-14,t_eval=grid,
                      max_step=t/24,method='DOP853')
        assert law.success
        arr=np.array([control(s)for s in grid])
        k=arr[:,2:4];f=law.y[3,-1]
        book=law.y[4,-1]+.5*np.log(1-self.Q**2)
        err=max(np.max(abs(law.y[:3].T-arr[:,4:])),abs(f-sol.y[1,-1]),
                abs(f-book),abs(sol.y[0,-1]),abs(law.y[2,-1]))
        assert err<2e-10
        rows=[self.Q,t,r,u,z,self.diff,self.baseline,f,self.baseline-f,
              k.min(),k.max(),max(abs(arr[:,6])),err]
        log=[[s,*v,*law.y[:,i]]for i,(s,v)in enumerate(zip(grid,arr))]if trace else []
        return rows,log
def run():
    rows=[];checks=[];path=[]
    for Q,T in [(2/7,1/4.19),(.2,.25),(.5,.8),(.65,1.5),(.4,3.)]:
        for r in [0,.001,.25,.49,.8,.95]:
            o=Motion(Q,T,r)
            a=[]
            for u in [-1e-5,1e-5,1e-4,5.e-4,.002,.005,.01]:
                with_trace=(u==.0005 and r==.49 and Q==2/7)
                row,log=o.run(u,with_trace)
                rows.append(row);path+=log;a.append(row[7])
            d=(a[1]-a[0])/2.e-5
            assert abs(d-o.diff)<5e-7
            checks.append([Q,T,r,o.z0,o.diff,d,abs(d-o.diff)])
    save('detour','Q T r u z slope base EP reduction sample_min_k sample_max_k max_cov_abs check',rows)
    save('first_variation','Q T r z exact numeric residual',checks)
    save('detour_run','t dp dotSigma k1 k2 a b c a_forward b_forward c_forward entropy heat_to_bath',path)
    print(max(u[-1]for u in rows),max(u[-1]for u in checks))
if __name__=='__main__':run()
