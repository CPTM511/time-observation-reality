"""Candidates for windowed mean distances. Top hats as in D, not an instrument response."""
from beam_limit import *
def data_vector(m,b,z,w):
    r=1+z;a=r*(1-w);c=r*(1+w)
    def block(v,l,h):
        u=(l+h)[:,None]/2+(h-l)[:,None]*d2/2
        f=1000/(m*u**3+b)**.5
        return (h-l)/2*((v(u)*f)@w2)
    amp=block(lambda u:1,np.ones_like(r),a)
    H=block(lambda u:1,a,c)/(c-a)
    return np.c_[amp+block(lambda u:(c[:,None]-u),a,c)/(c-a),H].reshape(-1)
def cand(w):
    f=Fit()
    z,y,V=f.z,f.y,f.V
    C=f.C
    def white(m,b):return np.linalg.solve(C,data_vector(m,b,z,w)-y)
    def A(a):
        m,b=a
        v=white(m,b)
        return [v@v-f.R**2, v@white(m,b+1.e-16j).imag*1.e16]
    sol=root(A,[360.,740.],tol=1.e-12)
    assert np.linalg.norm(A(sol.x))<1.e-9
    return dict(half=w,point=sol.x.tolist(),z=z.tolist(),mean=y.tolist(),cov=V.tolist())
if __name__=='__main__':print(json.dumps([cand(w)for w in [.005,.01,.02,.03]],indent=2))
