"""Prospective interference of two normalized measurement records.
Direct unitary construction and a state that certifies the matching upper bound.
The analytic result is in the M appendix. Not experimental data.
"""
import numpy as np,json
from math import sqrt
def norm1(A):return np.linalg.svd(A,compute_uv=False).sum()
def rt(A):
    w,v=np.linalg.eigh(A)
    if min(w)<-1.e-12:raise ValueError("nonpositive effect")
    return (v*np.sqrt(np.maximum(w,0)))@v.conj().T
def direct(u):
    d=len(u)
    A=np.zeros((d+1,d+1),complex)
    A[0,1:]=u.conj();A[1:,0]=u
    return A
def rotation(u,sn,cs):
    m=len(u)+1
    E=np.zeros((m,2),complex)
    E[0,0]=1;E[1:,1]=u
    R=np.array([[cs,sn],[-sn,cs]])
    return np.eye(m)+E@(R-np.eye(2))@E.conj().T
def frame(rng,d):
    # A random real orthonormal frame, including the imaginary directions.
    A=np.linalg.qr(rng.normal(size=(2*d,2*d)))[0]
    Z=A[:d]+1j*A[d:]
    return np.concatenate((Z,-Z),axis=1).T
def theory(d,s):
    y=sqrt(1-s*s)
    h=d+1+2*sqrt(d)*y
    a=(1+sqrt(d)*y)/h;b=(1+y/sqrt(d))/h
    c=sqrt((a+b)**2-4*s*s*a*b)
    return dict(one=y,joint=1-2*s*s/h,trace=(d-1+2*y)/(d+1),a=a,b=b,cs=y*(a+b)/c,sn=s*(a-b)/c)
def study(d,s,rng):
    vals=theory(d,s)
    a,b,cs,sn=[vals[k] for k in ['a','b','cs','sn']]
    m=d+1
    I=np.eye(m)
    rho=np.diag([a]+[b]*d)
    f=frame(rng,d)
    n=len(f)
    pt=[];qt=[];ht=[];high=0
    for u in f:
        A=direct(u)
        p=rt(I+s*A);q=rt(I-s*A);C=rotation(u,sn,cs)
        pt.append(p/sqrt(n))
        qt.append(q/sqrt(n))
        ht.append(C@p/sqrt(n))
        high+=norm1(p@rho@q)/n
    X=np.vstack(pt);Y=np.vstack(qt);U=np.vstack(ht)
    errs={k:float(np.max(abs(M))) for k,M in dict(
        trace_state=np.trace(rho)-1,complete_p=X.conj().T@X-I,
        complete_q=Y.conj().T@Y-I,complete_rot=U.conj().T@U-I,
        tight=f.T@f.conj()/n-np.eye(d)/d,
        witness_upper=high-vals['joint'],
        actual_lower=Y.conj().T@U-vals['joint']*I,
        trace_value=np.trace(Y.conj().T@X)/m-vals['trace']).items()}
    return vals,errs
def gates(d,s):
    # Repeat the last step of the short-first clock in C7 at its optimum
    # visibility ratio. Physical probe is a control by a path in the Z basis.
    from phase_windows import margin,pro
    from phase_family import unit,X,Y,Z,I
    rows=[]
    for tag,g in [(k,theory(d,s)[k]) for k in ('one','joint','trace')]:
        col,w,p,t=margin(g,1)
        st=np.linalg.eigh((I+col[0]*X+col[2]*Z)/2.)[1][:,-1]
        waves=[]
        for j in range(4):
            W=unit(X,j*np.pi/2)@unit(Z,j*np.pi/4)
            r=np.diag(st)@np.array([[1,0],[g,sqrt(max(0,1-g*g))]])
            waves.append((W@r).ravel())
        waves=np.array(waves)
        y=(np.trace(pro(w,1)@waves@waves.conj().T)/4).real
        assert abs(y-p)<1.e-13
        rows.append(dict(choice=tag,g=g,optimal_possible=g**2>.5,clock_probability=p,phase_threshold=t))
    return rows
def geometry(rng):
    # Stability checks for general noncommuting directions, including state
    # coherence. Verify each directional inequality in the proof separately.
    errs=[0.]*5;diff=[]
    for m in [2,3,4,5,7]:
        I=np.eye(m)
        for i in range(500):
            A=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            A=A+A.conj().T;A/=np.linalg.norm(A,ord=2)
            Z=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            r=Z@Z.conj().T;r/=np.trace(r)
            s=rng.uniform(.01,.999)
            P=rt(I+s*A);Q=rt(I-s*A);M=P@r@Q
            v=norm1(M);y=sqrt(1-s*s);gap=v-y
            comm=A@r-r@A;antisym=M-M.conj().T
            lo=np.trace(r@(I-A@A)).real
            di=[np.max(abs(P@antisym@Q+Q@antisym@P-2*s*comm)),
                v-1,y-v,lo*s*s/2-gap,s*s*norm1(comm)**2/8-gap]
            errs=np.maximum(errs,di);diff.append(gap)
    assert max(errs)<1.e-12
    return dict(n=len(diff),largest_residual=errs.tolist(),max_gap=max(diff))
def main():
    rng=np.random.default_rng(17490)
    errs={};n=0
    for d in (1,2,3,4,7):
        for s in [.01,.5,.7,.8,.999]+list(rng.uniform(.001,.997,size=35)):
            vals,err=study(d,s,rng)
            for k,v in err.items():errs[k]=max(errs.get(k,0.),v)
            assert vals['one']-1.e-12<=vals['joint']<=vals['trace']+1.e-12
            n+=1
    assert max(errs.values())<1.e-11
    return dict(type='synthetic, isometry and matched upper certificate',seed=17490,n=n,errors=errs,
        four_direction=[dict(speed=s,**theory(2,s)) for s in [.5,.7,.8,sqrt(3)/2,.95,.999]],
        c7=gates(2,.8),stability=geometry(rng))
if __name__=='__main__':print(json.dumps(main(),indent=2))
