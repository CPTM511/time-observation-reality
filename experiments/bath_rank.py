"""Integer/rational proof of the best TV and smallest deterministic sensor model at that TV.
Search from bath_station.py not required. Uses mantissa-free determinant evaluations for every asserted inequality."""
from bath_data import *
import itertools, math
from fractions import Fraction as Fr
ix=list(itertools.combinations(range(4),2))
TRAIN=[6,-6,6,6,6,3,-6,-1,-6,4,6,5,-6,-4,-6,-6,-6,-6,0,6,6,6,-6,-1]
TEST=[-5,-5,0,-5,-5,-5,5,-3,5,-5,-5,2,0,5,5,5,3,5,-3,-5,5,5,5,-4]
ALT=[296,-245,0,136,-25,185,175,143,111,-529,-67,132,127,22,-48,-143,-224,-5,94,48,25,-47,134,-295]
DEN=10**14
LO=97494502126810
def C(z):
    a=np.zeros((4,4,4),dtype=np.int64)
    for j in range(4):
        for t,(i,k)in enumerate(ix):a[j,i,k]=a[j,k,i]=z[6*j+t]
    return a
def grid(name):
    a=json.load(open('bath_analysis.json'))['primary'][0]['directions']['quartiles'][name]['counts']
    u=np.array(a).reshape((4,4,4)).transpose(1,0,2)
    return u,u+u.transpose(0,2,1),abs(u-u.transpose(0,2,1))
def det(A):
    x=0
    for p in itertools.permutations(range(len(A))):
        x+=(-1)**sum(p[k]>p[j]for j in range(len(p))for k in range(j))*math.prod(int(A[i,j])for i,j in enumerate(p))
    return x
def lowdet(X,Y):
    """Lower bound for determinant throughout the entrywise interval with endpoints X and Y (integer)."""
    x=0
    for p in itertools.permutations(range(len(X))):
        ordered=sorted([sorted((int(X[i,j]),int(Y[i,j])))for i,j in enumerate(p)])
        assert ordered[0][0]>0
        e=sum(p[k]>p[j]for j in range(len(p))for k in range(j))%2
        x+=(-1)**e*math.prod(u[e]for u in ordered)
    return x
def build(X,W,pr,ranks):
    f=[];groups=[]
    for j,(p,r) in enumerate(zip(pr,ranks)):
        v=X[j][np.ix_(p,p)].copy();y=W[j][np.ix_(p,p)].copy()
        for k in range(r):
            for i in range(k,4):
                rows=list(range(k))+[i]
                assert lowdet(v[rows,:k+1],y[rows,:k+1])>0
        val=(np.array(v,float)+np.array(y,float))*.5/DEN
        B=np.linalg.cholesky(val[:r,:r])
        B=np.linalg.solve(B,val[:r,:]).T
        B=np.maximum(B,0)[np.argsort(p)]
        f.append(B.T)
        groups.extend([j]*r)
    return np.vstack(f),np.array(groups)
def model(f,g):
    w=f.sum(1)**2
    a=f*f.sum(1)[:,None]
    pair=np.vstack([a[g==j].sum(0)for j in range(4)])
    F=a[:,g]*a[:,g].T/pair[g[:,None],g[None,:]]
    F=(F+F.T)/2
    assert np.max(abs(F.sum(0)-w))<1e-12
    return F
def triple(F,g):
    w=F.sum(1);E=np.eye(max(g)+1)[g]
    ip=F.T@E;op=F@E
    return np.einsum("ui,uj,uk,u->jik",ip,E,op,1/w)
def check(name):
    test=name=='test'
    u,q,d=grid(name);n=int(u.sum())
    L=q+C(TEST if test else TRAIN);R=q+C(ALT)if test else L
    for y in [L,R]:
        assert (abs(y-q)<=d).all()and np.array_equal(y.sum(2),y.sum(2).T)
        assert y.sum()==2*n and (y>0).all() and np.array_equal(y.transpose(0,2,1),y)
    # rank lower bound on every nearest feasible model, including the whole TV face
    ranks=[3 if test else 4,4,4,4];cert=[]
    for j,rank in enumerate(ranks):
        b=[]
        for k in range(1,rank+1):
            b.append(min(det(q[j,:k,:k]-d[j,:k,:k]*np.outer((1,*p),(1,*p)))for p in itertools.product((-1,1),repeat=k-1)))
        assert min(b)>0
        cert.append(b)
    # plane segment t. The lower rank drops by 1 at a determinant root.
    lo=LO if test else 0
    X=DEN*L.astype(object)+lo*(R-L).astype(object)
    Y=X+(R-L).astype(object)
    dl=det(X[0]);dh=det(Y[0])
    if test:assert dl>0>dh
    perms=[[3,2,1,0]if test else [3,2,0,1],[3,2,1,0],[0,1,2,3],[0,1,2,3]]
    f,g=build(X,Y,perms,ranks)
    f/=math.sqrt(2*n)
    F=model(f,g)
    tv=Fr(int(d.sum()),4*n)
    v=triple(F,g)
    emp=u/n
    assert abs(abs(emp-v).sum()/2-float(tv))<1e-13
    assert np.max(abs(v-L/(2*n)-(R-L)/(2*n)*lo/DEN))<1e-13
    assert F.min()>=0 and np.min(np.linalg.matrix_power((F>0).astype(int),3))>0
    return dict(n=n,ranks=ranks,tv=str(tv),tv_num=float(tv),sign_cert=cert,delta0=TEST if test else TRAIN,delta1=ALT if test else TRAIN,root=[[lo,DEN],[lo+int(test),DEN]],bracket=[str(dl),str(dh)],perms=perms,groups=g,stationary=F.sum(1),flows=F,emp=emp,triples=v,factors=f)
if __name__=='__main__':
    put({g:check(g)for g in ['train','test']})
