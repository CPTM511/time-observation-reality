"""Independent Pauli inversion and trace-one Frobenius projection.
Tensor order: first input (transpose), first result, second input (transpose),
second result. Channel convention W=4*rho. NumPy only for basic contractions."""
from program import *
from scipy.optimize import minimize
from functools import reduce
I=np.eye(16)/16.
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1,-1]),np.eye(2)],complex)
R=np.array([(sig[-1]+s*sig[i])/2 for i in range(3)for s in (1,-1)])
pauli=np.array([reduce(np.kron,(sig[i].T,sig[j],sig[k].T,sig[l]))for i,j,k,l in np.ndindex((4,)*4)])
assert np.max(abs(np.einsum('aij,bji->ab',pauli,pauli)-16*np.eye(256)))<1e-12
# trace condition + no signalling from input two to the preceding result
fixed=np.array([l==3 and (k!=3 or j==3) for i,j,k,l in np.ndindex((4,)*4)])
assert fixed.sum()==52
A=pauli[fixed]/4
target=np.zeros(52);target[-1]=.25
def decomp(M,frame=pauli):return np.einsum('...ij,kji->...k',M,frame).real
def mat(c,frame=pauli):return np.einsum('...k,kij->...ij',c,frame)
def linmap(w=None):
    # Input to contraction: each (first preparation, first measurement+/−,
    # second preparation, second measurement+/−). Reconstruct W/4.
    if w is None:w=np.ones((4,3))/3
    fs=[]
    for j in range(4):
        f=np.zeros((4,6))
        for k in range(3):
            f[k,2*k:2*k+2]=[1,-1];f[3,2*k:2*k+2]=w[j,k]
        fs.append(f)
    return reduce(np.kron,fs)/4
def single_axis(i):
    z=np.zeros((4,3));z[:,i]=1;return z
def select(P):
    return P.transpose(0,1,4,2,3,5).reshape(-1)
def unselect(P):
    return P.reshape(6,3,2,6,3,2).transpose(0,1,3,4,2,5)
def inversion(P,L):
    c=np.einsum("ij,j->i",L,select(P))
    return mat(c)/16
def forwards(M):
    # probabilities of the outcome-regrouped table
    F=np.array([R.transpose(0,2,1),R,R.transpose(0,2,1),R])
    a=4*M.reshape((2,)*8)
    x=np.einsum("aei,bfj,cgk,dhl,ijklefgh->abcd",*F,a,optimize=True)
    assert np.max(abs(x.imag))<1e-10
    return unselect(x.real)
def affine(M):
    return M-mat(decomp(M,A)-target,A)
def pos(M):
    w,v=np.linalg.eigh(M)
    return (v*np.maximum(0,w))@v.conj().T
def herm(M):return (M+M.conj().T)/2
def pt(M):return M.reshape(4,4,4,4).transpose(2,1,0,3).reshape(16,16)
def project(M,diagnostic=False):
    # Minimize 1/2 ||(M + A* y)+||^2 - <target,y> over y.
    def evaldual(y):
        X=pos(M+mat(y,A))
        return .5*np.vdot(X,X).real-y@target,decomp(X,A)-target
    answer=minimize(evaldual,target-decomp(M,A),jac=True,method='L-BFGS-B',
                    options={'ftol':1e-15,'gtol':1.e-12,'maxiter':1000,'maxcor':22})
    y=answer.x
    for k in range(16):
        w,v=np.linalg.eigh(M+mat(y,A))
        p=np.maximum(0,w);X=(v*p)@v.conj().T
        delta=target-decomp(X,A)
        if np.linalg.norm(delta)<3e-13:break
        G=w[:,None]-w[None,:]
        D=np.divide(p[:,None]-p[None,:],G,out=np.broadcast_to(w[:,None]>0,G.shape).astype(float),where=abs(G)>1e-13)
        B=v.conj().T@A@v
        H=np.einsum("kij,lji->kl",B*D,B).real
        y+=np.linalg.lstsq(H,delta,rcond=1.e-12)[0]
    err=np.linalg.norm(decomp(X,A)-target)
    assert err<2.e-10 and min(np.linalg.eigvalsh(X))>-1e-11
    Y=X-M-mat(y,A)
    comp=np.linalg.norm(Y@X)
    assert min(np.linalg.eigvalsh(Y))>-1e-10 and comp<2e-10
    if diagnostic:return X,[answer.nit,k,err,comp]
    return X
def entropy(r):
    e=np.linalg.eigvalsh(r);e=e[e>1e-13]
    return -e@np.log(e)
def metrics(M):
    Q=M.reshape(4,4,4,4)
    U=np.trace(Q,axis1=1,axis2=3)
    V=np.trace(Q,axis1=0,axis2=2)
    g=np.linalg.eigvalsh(pt(M))
    return np.array([entropy(U)+entropy(V)-entropy(M),-np.minimum(0,g).sum(),g.min(),
                     np.linalg.norm(M-np.kron(U,V))])
table1=np.array([[.2318,.0215],[.0446,.0043],[.0382,.0044],[.0471,.0057],[.0364,.0053],
                 [.0467,.0049],[.0579,.0065],[.0540,.0055],[.0462,.0059],[.0421,.0048]])
def run():
    rng=np.random.default_rng(334712)
    frames=[linmap(single_axis(i))for i in (2,0,1)]+[linmap()]
    for j in range(4):
        t=rng.standard_normal((16,16))+1j*rng.standard_normal((16,16))
        M=project(herm(t)*.02)
        x=forwards(M)
        assert np.max(abs(regroup(x).sum(axis=(-1,-2))-1))<1.e-10
        for L in frames:assert np.linalg.norm(inversion(x,L)-M)<1.e-12
    rows=[];diffs=[];allops=[]
    refs=list(csv.reader((base/'raw'/'paired-reports.csv').open()))[1:]
    for j,name in enumerate(names):
        for source in ('groups','program'):
            x=archive[j].astype(float)
            x/= x.sum(axis=(-1,-2),keepdims=True) if source=='groups' else N[j]
            for f,L in zip('zxyu',frames):
                a=inversion(x,L)
                M,info=project(a,True)
                allops.append(M)
                pred=regroup(forwards(M))
                resid=abs(pred-raw[j]/N[j])
                e=np.linalg.eigvalsh(a);m=metrics(M)
                rows.append([name,source,f,*m,e.min(),np.linalg.norm(a-M),np.linalg.norm(affine(a)-M),
                             np.max(resid),np.max(resid.sum(axis=(-1,-2)))/2,np.sqrt((resid**2).mean()),*info])
                if source=='groups'and f=='z':
                    print(j,name,'ref',*table1[j],'ours',m[:2].round(7),'resid',round(rows[-1][11],6))
                    assert name==refs[j][0]
                    pp,pn,jp,ep,jn,en=map(float,refs[j][1:])
                    assert abs(jp-table1[j,0])<.00005 and abs(jn-table1[j,1])<.00005
                    diffs.append([name,*table1[j],*m[:2],*(m[:2]-table1[j]),m[0]-pp,m[1]-pn,(m[0]-jp)/ep,(m[1]-jn)/en])
        print('   all ungrouped',m[:2].round(7),flush=True)
    write('projection','time normalization axis D N pt_min product_norm raw_min shift shift_affine prob_max tv_max rms outer inner trace_error complementarity',rows)
    write('published','time D_pub N_pub D N diffD diffN diff_py_D diff_py_N delta_bar_D delta_bar_N',diffs)
    # Store text, avoiding serialization of executable Python objects.
    write('matrices','time normalization axis i j real imag',
          [[*row[:3],i,j,M[i,j].real,M[i,j].imag] for row,M in zip(rows,allops)for i in range(16)for j in range(i,16)])
if __name__=='__main__':run()
