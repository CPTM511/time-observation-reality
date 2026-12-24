"""Integer certificates for per-program maximum total variation.
The verifier builds its own Pauli signs and program design.
Only --build reads numerical proposals from minimax.py."""
from program import *
from fractions import Fraction as F
from flint import fmpz_mat
import sys

subs=[v for v in product([0,1],repeat=4)if 0<sum(v)<4]
words=[w for w in np.ndindex((4,)*4)
       if w[3]!=3 or (w[2]==3 and w[1]!=3)]
assert len(words)==204
def psign(w):
    return (-1)**(int(w[0]==1)+int(w[1]==1))
sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]),np.eye(2)]
def term(w):
    a,b,c,d=[sig[i]for i in w]
    X=np.kron(np.kron(a.T,b),np.kron(c.T,d))
    R=np.block([[X.real,-X.imag],[X.imag,X.real]])
    return R.astype(np.int64)
frame=np.array([term(w)for w in words])
sgn=np.array([psign(w)for w in words])
def design():
    p,i,k,j,r,s=np.indices((6,3,6,3,2,2),dtype=np.int64).reshape(6,-1)
    def fac(axis,sign,pauli):
        if pauli==3:return 1
        return (axis==pauli)*(1-2*(sign%2))
    def row(a,b,c,d):
        return fac(p//2,p,a)*fac(i,r,b)*fac(k//2,k+r,c)*fac(j,s,d)
    X=np.array([row(*w)for w in words],np.int64).T.reshape(324,4,-1)
    assert np.max(abs(X.sum(axis=1)))==0
    return np.einsum('tag,ma->tmg',X,subs).reshape(-1,204).copy()
L=design()
def rhs(k):
    n=int(N[k])
    return ((4*raw[k].reshape(324,4)-n)@np.array(subs).T).reshape(-1)
def strict(M):
    # Sylvester's criterion, no floating eigenvalue decisions.
    assert all(M[i][j]==M[j][i]for i in range(32)for j in range(i))
    T=M.tolist() if isinstance(M,np.ndarray) else M
    for l in range(1,33):
        if fmpz_mat([list(map(int,r[:l]))for r in T[:l]]).det()<=0:return False
    return True
def check(k,ppt,data):
    den=int(data['den']);c=list(map(int,data['coeff']))
    assert len(c)==204 and max(map(abs,c))<=den
    n=int(N[k]);R=rhs(k)
    for u in range(ppt+1):
        M=np.einsum('i,ijk->jk',np.array(c,dtype=np.int64)*sgn**u,frame) if (max(map(abs,c))*205+den<2**62) else sum(int(v)*a.astype(object)for v,a in zip(c,frame*sgn[:,None,None]**u))
        for i in range(32):M[i,i]+=den
        assert strict(M)
    if 4*sum(map(abs,c))<2**62:
        v=L@np.array(c,dtype=np.int64)
    else:v=L.astype(object)@np.array(c,dtype=object)
    a=[n*int(x)-den*int(r) for x,r in zip(v,R)]
    hi=F(max(a),4*n*den)
    w=[0]*len(R)
    for i,j in data['weights']:
        assert w[i]==0 and j>0
        w[i]=int(j)
    Z=data['positive']
    assert len(Z)in (0,1+ppt)
    assert sum(w)>0 and 4*sum(w)<2**62
    diag=0
    residual=4*(np.array(w,dtype=np.int64)@L)
    for u,z in enumerate(Z):
        assert strict(z)
        assert sum(abs(a)for r in z for a in r)<2**59
        diag+=sum(z[i][i] for i in range(32))
        residual-=np.einsum('ijk,jk->i',frame,np.array(z,np.int64))*sgn**u
    gap=sum(abs(int(x))for x in residual)
    lo=F(-n*(diag+gap)-4*sum(int(v)*int(r) for v,r in zip(w,R)),16*n*sum(w))
    assert 0<=lo<=hi<=1
    return lo,hi,gap
def construct(k,ppt,mode):
    d=np.loadtxt(out/('candidates' if mode=='c' else 'cross')/f'{k}{ppt}.txt')
    X=d[:204];W=d[204:4740];Z=d[4740:].reshape(-1,32,32)
    n=int(N[k]);R=rhs(k)
    x0=np.rint(X*1e11).astype(np.int64)
    active=np.where(W>.01)[0]
    # Tight affine obstruction with equal weights? Round within its exposed face.
    if len(active)>=2 and len(active)<=8 and np.max(abs(L[active].sum(axis=0)))==0:
        from math import lcm
        rows=L[active[:-1]]
        h=fmpz_mat((rows@rows.T).tolist())
        if h.det()!=0:
            T=-F(int(R[active].sum()),len(active)*n)
            rhs0=[F(int(R[i]),n)+T-F(int(a),10**11)for i,a in zip(active[:-1],rows@x0)]
            s=h.inv().tolist()
            b=[sum(F(str(u))*z for u,z in zip(row,rhs0))for row in s]
            f=[F(int(x),10**11)+sum(int(y)*t for y,t in zip(r,b))for x,r in zip(x0,rows.T)]
            e=lcm(*(y.denominator for y in f))
            data={'coeff':[int(e*y)for y in f],'den':e,'weights':[[int(i),1]for i in active],'positive':[]}
            try:
                lo,hi,_=check(k,ppt,data)
                if lo==hi:return data
            except AssertionError:pass
    # General case: add a small rational identity shift and normalize.
    M=np.einsum('i,ijk->jk',x0,frame)
    P=np.einsum('i,ijk->jk',x0*sgn,frame)
    e=10**11
    for V in [M,P][:1+ppt]:
        e=max(e,int(np.ceil(-np.linalg.eigvalsh(V)[0]))+3)
    w=np.maximum(0,np.rint(W*1e14)).astype(np.int64)
    zz=[]
    for m in Z:
        u=np.rint((m+m.T)*5e13).astype(np.int64)
        u+=np.eye(32,dtype=np.int64)*max(0,int(np.ceil(-np.linalg.eigvalsh(u)[0]))+2)
        zz.append(u.tolist())
    return {'coeff':x0.tolist(),'den':int(e),'weights':[[int(i),int(w[i])]for i in np.where(w>0)[0]],'positive':zz}
def run():
    folder=base/'integer-certificates'
    if '--build'in sys.argv:folder.mkdir(exist_ok=True)
    rows=[]
    for k,nm in enumerate(names):
        for p in [0,1]:
            path=folder/f'{k}{p}.json'
            if '--build'in sys.argv:
                z=construct(k,p,'c')
                check(k,p,z)
                path.write_text(json.dumps(z,separators=(',',':'))+'\n')
            d=json.loads(path.read_text())
            l,h,g=check(k,p,d)
            print(k,p,str(l)if l==h else (round(float(l),10),round(float(h),10)),flush=True)
            rows.append([nm,p,str(l),str(h),float(l),float(h),float(h-l),len(d['weights']),g])
    write('certificates','time ppt lower_fraction upper_fraction lo hi width weights residue',rows)
if __name__=='__main__':run()
