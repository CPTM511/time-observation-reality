"""Synthetic checks of symmetry, embedding, finite axes and conditional operations.
No experimental use of higher spatial dimensions.
"""
import json,itertools,numpy as np
from math import sqrt,cosh,sinh,exp,acosh,atanh
from record_compress_probe import spin,I,X,Y,Z
from record_mark import direct
def minus(A):return np.max(abs(A))
def f(t,A):
    return np.mean(np.sqrt(np.maximum(0,t*t-np.linalg.eigvalsh(A)**2)))
def unit(x):return x/np.linalg.norm(x)
def gsum(basis,u):return np.einsum('i,ijk->jk',u,basis)
def timeup(b):
    # b is a vector of spatial rapidities
    y=np.linalg.norm(b);u=unit(b) if y else b
    a=cosh(y);x=sinh(y)*u
    return np.block([[np.array([[a]]),x[None,:]],[x[:,None],np.eye(len(b))+(a-1)*np.outer(u,u)]])
def lie(basis):
    E=np.eye(len(basis[0]))
    dst=np.concatenate([np.stack([(q@w+w@q-2*np.trace(q@w)/len(E)*E).flatten() for q in basis]).T for w in basis],axis=0)
    return len(basis)-np.linalg.matrix_rank(np.vstack([dst.real,dst.imag]),tol=1.e-10)
def partial(rng):
    axes=[np.kron(Z,I),np.kron(X,I),np.kron(X,Z)]
    assert lie(axes)==1 and lie(axes[1:])==0 and lie(spin(4))==4
    err=0;off=0
    for _ in range(500):
        x=unit(rng.normal(size=3))*.47
        p=f(1,gsum(axes,x))
        for k in [0,1]:
            speed=np.zeros(3);speed[k]=rng.uniform(-.7,.7)
            a=timeup(speed)@np.r_[1,x]
            y=gsum(axes,a[1:])
            if np.linalg.norm(y,ord=2)>=a[0]:continue
            q=f(a[0],y)
            if not k:err=max(err,abs(p-q))
            else:off=max(off,abs(p-q))
    assert err<1.e-12 and off>.01
    # Direct ray-series evaluation using 1st, 2nd and 3rd t derivatives.
    er=0
    for i in range(500):
        a=rng.random(5);t=rng.uniform(1.1,2)
        w=np.sqrt(t*t-a);w1=t/w;w2=-a/w**3;w3=3*a*t/w**5
        y=2*np.mean(w)*np.mean(w3)+6*np.mean(w1)*np.mean(w2)
        z=np.mean([3*t*(r-s)**2*(t**4-r*s)/sqrt((t*t-r)*(t*t-s))**5 for r in a for s in a])
        er=max(er,abs(y-z))
    assert er<1.e-10
    return dict(lie=[lie(x) for x in [axes,axes[1:],spin(4)]],n=500,error=err,nonexample=off,time_3rd_diff=er)
def embed(rng):
    # Deliberately non-rest-aligned embedding into an ambient space of 4x4 blocks
    # with unequal coefficients. Use 3+1 spacetime as source.
    S=spin(4);m=len(S[0]);A=(1.35,.65);t0=1.8
    err=0
    for j in range(500):
        x=unit(rng.normal(size=3))*rng.uniform(.01,.96)
        t,y=1.,x
        t1,*y1=timeup(rng.normal(size=3)*.45)@np.r_[t,x]
        D=[w*gsum(S[:3],y1)+sqrt(t0*t0-w**2)*t1*S[3] for w in A]
        B=np.block([[D[0],np.zeros((m,m))],[np.zeros((m,m)),D[1]]])
        err=max(err,abs(f(t0*t1,B)-sqrt(t*t-x@x)))
        for w,L in zip(A,D):
            err=max(err,minus((t0*t1)**2*np.eye(m)-L@L-w*w*(1-x@x)*np.eye(m)))
    assert err<1.e-9
    return dict(number=500,maximum_error=err)
def dim(rng):
    X0=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1.]])/2
    m2=[gsum(spin(3),v) for v in X0]
    m3=[direct(v) for v in np.vstack((np.eye(2),1j*np.eye(2)))]
    k=spin(4)
    err=0
    for i in range(600):
        x=unit(rng.normal(size=4))
        err=max(err,abs(np.linalg.norm(gsum(m3,x),2)-1),abs(np.linalg.norm(gsum(k,x),2)-1),max(0,np.linalg.norm(gsum(m2,x),2)-1))
    out=[]
    for v in [.3,.5,.8,sqrt(1-(5/11)**2),.92,.99]:
        s=sqrt(1-v*v)
        num=[max(f(1,v*a) for a in A) for A in (m2,m3,k)]
        err=max(err,minus(np.array(num)-[sqrt(1-.75*v*v),(1+2*s)/3,s]))
        out.append(dict(s=v,levels=num))
    assert err<1.e-12
    # robust rounding on perturbed 4-axis tuples. Average of two Clifford
    # representations retains the global norm bound by convexity.
    zz=[]
    for step in [1.e-6,1.e-5,.0001,.001,.005]:
        U=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
        G=(1-step)*k+step*(U@k@U.conj().T)
        J=np.eye(4)
        s=.8;y=.6
        C=np.mean([f(1,s*h) for h in G])
        kappa=2*4*4*(C-y)/s**2
        assert all(np.linalg.norm(J-a@a,2)<kappa+1.e-12 for a in G)
        F=[]
        for g in G:
            b=g
            for w in F:b=(b-w@b@w)/2
            lam,V=np.linalg.eigh(b)
            F.append((V*np.sign(lam))@V.conj().T)
        defect=max(minus(u@v+v@u-2*int(i==j)*J) for i,u in enumerate(F) for j,v in enumerate(F))
        dist=max(np.linalg.norm(w-v,2) for w,v in zip(F,G))
        cert=False
        if kappa<1:
            D=13*(kappa+1-sqrt(1-kappa))
            cert=bool(D<sqrt(1-kappa))
            if cert:assert dist<2*D+1-sqrt(1-kappa)
        zz.append(dict(perturb=step,kappa=kappa,proof_condition=cert,actual_distance=dist,after_defect=defect))
        assert defect<1.e-12
    return dict(equalities=out,error=err,noise=zz)
def cp(rng):
    err=0;done=0;counts=[]
    for d in [2,3,4,5,6,7]:
        H=spin(d);m=len(H[0]);E=np.eye(m)
        for i in range(90):
            v=unit(rng.normal(size=d))*rng.uniform(0.01,2.)
            u=np.linalg.norm(v);A=gsum(H,unit(v))
            B=E*cosh(u/2)+A*sinh(u/2)
            x=rng.normal(size=d+1)
            a=timeup(v)@x
            err=max(err,minus(B@(x[0]*E+gsum(H,x[1:]))@B-a[0]*E-gsum(H,a[1:])))
            ev=np.linalg.eigvalsh(B@B*exp(-u))
            err=max(err,abs(ev[0]-exp(-2*u)),abs(ev[-1]-1))
            if d%2:
                v0=cosh(u)
                if d==3:r=2.
                else:
                    # (d-2)k0-k1=d-1, k1=k0-r; k0*k1=1+c*r
                    # solve monotone on a verified bracket
                    def gap(r):return (d-3)*(sqrt(4+4*r*v0+r*r)+r)/2+r-d+1
                    p=0.;q=2.
                    for j in range(70):
                        r=(p+q)/2
                        if gap(r)<=0:p=r
                        else:q=r
                    r=(p+q)/2
                z=-.5*atanh(2*sinh(u)/(2*cosh(u)+r))
                R=timeup(unit(v)*z);L=timeup(v);L[0,0]+=r
                M=R@L@R
                vals=np.linalg.svd(M[1:,1:],compute_uv=False)
                err=max(err,minus(M[0,1:]),abs(sum(vals)/M[0,0]-(d-2)))
                done+=1
        T=[np.kron(g.T,g) for g in H];C=np.eye(m*m)
        for V in T:C=C@V
        n=0;bad=0
        for signs in itertools.product([1,-1],repeat=d):
            A=np.eye(m*m)
            for b,V in zip(signs,T):
                A=(A+b*A@V)/2
            if np.trace(A).real>.5:n+=1;bad+=int(np.prod(signs)==-1)
        if d%2:assert minus(C-np.eye(m*m))<1.e-12 and bad==0 and n==2**(d-1)
        counts.append([d,n,bad])
    assert err<2.e-12
    return dict(boost_trials=540,noise_cases=done,axis_supports=counts,maximum_error=err)
if __name__=='__main__':
    rng=np.random.default_rng(71349)
    print(json.dumps(dict(type='synthetic operational and geometric checks',seed=71349,
             partial=partial(rng),embedding=embed(rng),dimensions=dim(rng),cp=cp(rng)),indent=2,default=lambda x:x.item()))
