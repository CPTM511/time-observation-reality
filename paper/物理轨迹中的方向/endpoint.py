"""A reachable three-site counterexample. Arbitrary diagonal controls in [0,2.5].
Certify an endpoint with a nonzero path covariance lower bound.
The second half implements a Krawczyk inclusion in Arb with physical units
as exact fractions. No sampled maximum is used as a rigorous upper bound."""
from network import *
from flint import arb,arb_mat,ctx
from scipy.optimize import root
eq=[(0,0),(1,1),(0,1),(0,2)]
def step(M,C,k,l,t):
    d=np.array([k,l,k])
    V=np.diag(1./d);E=expm(-M*d*t)
    return V+E@(C-V)@E.T
def endpoint(M,x,t):
    U=step(M,np.eye(3),*x[:2],t)
    return step(M,U,*x[2:],t)
def arb_image(x,T,r):
    def identity(n):
        return arb_mat([[int(i==j)for j in range(n)]for i in range(n)])
    def diag(a,b):
        return arb_mat([[a,0,0],[0,b,0],[0,0,a]])
    M=identity(3)*(1-r)+arb_mat(3,3,[r]*9)
    C=identity(3)
    der=[arb_mat(3,3)for _ in x]
    for h in [0,2]:
        k,l=x[h:h+2]
        A=M*diag(k,l)*(-T/2)
        V=diag(1/k,1/l)
        E=A.exp();F=E.transpose()
        S=C-V;new=V+E*S*F
        der=[E*u*F for u in der]
        for j in [0,1]:
            D=M*diag(1-j,j)*(-T/2)
            R=arb_mat(6,6)
            for i,g in product(range(3),repeat=2):
                R[i,g]=A[i,g];R[i+3,g+3]=A[i,g];R[i,g+3]=D[i,g]
            G=R.exp()
            H=arb_mat([[G[i,g+3]for g in range(3)]for i in range(3)])
            W=diag(-(1-j)/k**2,-j/l**2)
            der[h+j]=der[h+j]+W-E*W*F+H*S*F+E*S*H.transpose()
        C=new
    err=C-diag(arb(5)/7,arb(9)/7)
    return arb_mat(4,1,[err[i,j]for i,j in eq]),arb_mat([[d[i,j]for d in der]for i,j in eq])
def check(x,T,r):
    # p is an exact binary centre. Floats serve to select a centre only.
    ctx.prec=224
    p=[arb(float(t))for t in x]
    T=arb(T)/100;r=arb(r)/100
    rad=arb(2)**(-40)
    v=[u+arb(0,rad) for u in p]
    f,J=arb_image(p,T,r)
    _,G=arb_image(v,T,r)
    Y=J.inv().mid();I=arb_mat([[int(i==j)for j in range(4)]for i in range(4)])
    assert all(0<t<arb(5)/2 for t in v)and abs(Y.det())>0
    R=I-Y*G
    q=max(sum(abs(R[i,j]).upper()for j in range(4))for i in range(4))
    assert q<1
    B=-Y*f+R*arb_mat(4,1,[arb(0,rad)]*4)
    a=max(abs(t).upper()for t in B.entries())
    assert a<rad
    return float(a/rad),float(q)
def make_end():
    rows=[]
    for hundred,r in product([70,80,100,125,150,250],[1,10,20,35,49]):
        T=hundred/100;rho=r/100
        M=np.full((3,3),rho);np.fill_diagonal(M,1.)
        target=np.diag([5/7,9/7,5/7])
        fn=lambda x:np.array([(endpoint(M,x,T/2)-target)[i,j]for i,j in eq])
        x=root(fn,[2.,.35,1.32,.88],tol=1.e-12).x
        assert max(abs(fn(x)))<1e-12 and x.min()>0 and x.max()<2.5
        a,q=check(x,hundred,r)
        B,p,h=witness(M,[np.eye(3),target],np.full(3,2.5),T)
        low=abs(p[(0,2)])/h[(0,2)]
        U=step(M,np.eye(3),*x[:2],T/2)
        states=np.array([step(M,np.eye(3),*x[:2],t)if t<=T/2 else step(M,U,*x[2:],t-T/2)
                         for t in np.linspace(0,T,401)])
        states[:,range(3),range(3)]=0
        pos=np.unravel_index(np.argmax(abs(states)),states.shape)
        peak=abs(states[pos])
        assert peak>=low
        rows.append([T,rho,*x,a,q,low,peak,*pos,*[float(t).hex()for t in x]])
    save('reachable','T rho k0 l0 k1 l1 containment contraction min_cross sampled tick i j k0_binary l0_binary k1_binary l1_binary',rows)
if __name__=='__main__':make_end()
