"""Robust local extraction proof, blockwise operator and clock checks."""
from pair_screen import save
from carriers import target,linear
from math import sqrt,cos,sin,acos
import numpy as np
I=np.eye(2);X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.]);Y=np.array([[0.,-1j],[1j,0.]])
kron=np.kron
def vector(f):
    return np.array([sqrt(1+f),sqrt(1-f),sqrt(1+f),-sqrt(1-f)])/2
def params(f,z):
    a=f*f-z*z
    h=(1-f*f)*z/a
    c=f*sqrt((1-f*f)*(1-z*z))/a
    lam=f*(1-z*z)/a
    K=max((lam+sqrt(1+c*c))/(h*z),f/(1-z))
    return h,c,lam,K
def certificate(f,z):
    h,c,lam,K=params(f,z)
    P=vector(f)
    J=np.eye(4);T=J-np.outer(P,P)
    vals=np.sort(np.r_[np.linspace(0,1,1601),z,z/2,(1+z)/2])
    base=kron(X,I)
    O=base+h*vals[:,None,None]*kron(I,Z)+c*np.sqrt(1-vals*vals)[:,None,None]*kron(Z,X)
    G=lam*J-O
    r0=abs(np.linalg.eigvalsh(O)[:,-1]-np.sqrt(lam*lam-(c*c-h*h)*(vals-z)**2)).max()
    r1=np.linalg.eigvalsh(K*G-T)[:,0].min()
    r2=np.linalg.eigvalsh((2*lam/(c*c-h*h))*G-(vals-z)[:,None,None]**2*J)[:,0].min()
    r3=np.max(abs(G[np.argmin(abs(vals-z))]@P))
    assert max(r0,-r1,-r2,r3)<2.e-9
    return [f,z,h,c,lam,K,len(vals),r0,r1,r2,r3]
def three():
    # Path C (+/-), logical single excitation |01>,|10> in A,B.
    H=kron(X,X)+kron(Y,Y)
    YL=(kron(Y,X)-kron(X,Y))/2;ZL=(kron(Z,I)-kron(I,Z))/2
    assert np.allclose(1j*(H@ZL-ZL@H),2*(kron(Y,X)-kron(X,Y)))
    # Explicit controlled unitary and explicit depolarization.
    from scipy.linalg import expm
    J=np.eye(4);P=np.array([0,1,0,0])
    plus=np.diag([1.,0.]);minus=I-plus
    rows=[]
    for f in [.13,.37,.5,1/sqrt(2),.81,.97]:
        U=expm(-1j*acos(f)/4*kron(Z,H))
        ket=U@np.kron(np.array([1,1])/sqrt(2),P)
        for z in [0.,.15,1/sqrt(3),f,.91]:
            B=[-z*ZL+t*sqrt(1-z*z)*(-YL) for t in [1,-1]]
            m1,m2=[.5*(J+b)for b in B]
            for R in [.6,.9,2*sqrt(2)/3,.96,1.]:
                state=R*np.outer(ket,ket.conj())+(1-R)*np.eye(8)/8
                tr=lambda a,b:np.einsum('ij,ji->',state,kron(a,b)).real
                v=tr(X,J);D=tr(Z,-YL);s=tr(plus,m1)+tr(minus,m2);e=tr(minus,m1)+tr(plus,m2)
                W=linear(v,D,s,e)
                cost=0.
                for a,g in [(plus,1),(minus,-1)]:
                    table=2*np.diag(state[:4,:4] if g==1 else state[4:,4:]).real
                    L=2*sum(np.sqrt(table[:2]*table[2:]))
                    d=2*g*(tr(a,kron(X,Y))-tr(a,kron(Y,X)))/sqrt(2)
                    L2=sqrt(1-R)*(sqrt(1+R-2*R*f)+sqrt(1+R+2*R*f))/2
                    cost=max(cost,abs(L-L2),abs(d-sqrt(2)*D))
                err=max(cost,max(abs(np.array(target(R,f,z))-[v,D,s,e])))
                assert err<1e-12 and W<=3*sqrt(2)+1e-12
                rows.append([f,z,R,v,D,s,e,W,d,L,d-L,err])
    return rows
def run():
    checks=[certificate(f,c*f)for f in [.1,.2,.35,.5,.71,.9,.99]for c in [.1,.35,.65,.87,.99]]
    checks.append(certificate(1/sqrt(2),1/sqrt(3)))
    models=three()
    print(sum(q[6]for q in checks),max(max(abs(x)for x in r[7:])for r in checks),checks[-1])
    print('max clock err',max(r[-1]for r in models))
    save('extraction','f z h c Lambda K grid spectrum projector angle target',checks)
    save('three','f z R v D s e contrast inner capacity inner_gap residual',models)
if __name__=='__main__':run()
