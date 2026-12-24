"""Locate the limiting positive constant-potential history and a set of dual prices.
r=1+z, m and C in units of 10^-6."""
from beam_matter import *
def bg(m,b,z):
    X=np.r_[1.,1+z]
    M=[];w=[]
    for a,u in zip(X,X[1:]):
        r=(a+u)/2+(u-a)*d2/2
        f=1.e3/(b+m*r**3)**.5
        M.append((u-a)/2*(w2@f))
        w.append(1000/(b+m*u**3)**.5)
    return np.c_[np.cumsum(M),w].reshape(-1)
def find():
    f=Fit()
    z,y,V=f.z,f.y,f.V
    S=np.linalg.inv(V)
    def J(a):
        m,b=a
        v=bg(m,b,z)-y
        d=bg(m,b+1.e-16j,z).imag*1.e16
        return v@S@v-f.R**2,d@S@v
    sol=root(J,[360.,775.],tol=2.e-13)
    assert np.linalg.norm(J(sol.x))<1.e-9
    m,b=sol.x
    v=bg(m,b,z)
    h=S@(v-y)
    # h is the outward normal in measurement space
    a=1+z[0]; _,j=integ(v[1],m/1.e6,a,1.)
    tau=sum(h[::2])
    g=tau-np.cumsum(h[:-2:2])
    p=(h[1]-tau*j)*v[1]
    s=[]
    def advance(x,p,g):
        r=np.exp(x);y=1.e3/np.sqrt(b+m*r**3)
        return 3*m*r**3/(b+m*r**3)*p+g*r*y
    for i,c in enumerate(g):
        x=np.log1p(z[i:i+2])
        test=solve_ivp(advance,x,[p],args=(c,),rtol=1.e-13,atol=1.e-13,dense_output=True)
        t=np.linspace(*x,81)
        d=test.sol(t)[0]
        q=d[-1]
        s.append(dict(incoming=p,outgoing=q,dsmin=float(min(advance(t,d,c)))))
        p=q+h[2*i+3]*v[2*i+3]
    return dict(point=[m,b],z=z.tolist(),cov=V.tolist(),mean=y.tolist(),prediction=v.tolist(),normal=h.tolist(),tau=tau,
        tariffs=g.tolist(),weights=s,final=p,chi=f.R**2)
if __name__=='__main__':print(json.dumps(find(),indent=2))
