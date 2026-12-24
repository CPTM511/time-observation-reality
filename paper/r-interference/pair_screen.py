"""Initial two-ion screen, using the previously published Pauli setting grid.
The tilted readout is a conditional tomography prediction, not an observed axis.
See direction-marker-plan.md for the design."""
from pathlib import Path
from scipy.io import loadmat
import numpy as np,hashlib,csv,itertools
base=Path(__file__).resolve().parent
data=base.parent/'b-ion-records'/'data'
out=base/'results';out.mkdir(exist_ok=True)
def save(name,fields,rows):
    cols=fields.split()
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='')as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(cols)
        for r in rows:
            assert len(cols)==len(r),(r,cols)
            w.writerow([format(v,'.13g')if isinstance(v,(float,np.floating))else v for v in r])
    print(name,len(rows),flush=True)
def get():
    mat=data/'data_20.mat'
    assert hashlib.sha256(mat.read_bytes()).hexdigest()=='59d9785422fdb383dc18c62884e9fc28b656f2c22d6692357a18465fc4b98aee'
    letters=np.array([list(x)for x in (data/'settings.txt').read_text().splitlines()])
    assert letters.shape==(27,20)
    sign=1-2*(letters=='y')
    for time,rows in enumerate(loadmat(mat)['data'][0]):
        assert (rows[:,0]==np.arange(27)).all()
        z=rows[:,1:].astype(int)
        X=(1.-2.*((z[:,:,None]>>np.arange(19,-1,-1))&1))*sign[:,None,:]
        yield time,X,np.char.upper(letters)
def getm(X,W):
    pol=np.array([X[W[:,i]=='Z',:,i].mean()for i in range(20)])
    C=np.zeros((20,20,2,2))
    for i in range(20):
        for j in range(i):
            if (i-j)%3==0:continue
            for x,y in itertools.product(range(2),repeat=2):
                use=(W[:,i]=='XY'[x])&(W[:,j]=='XY'[y])
                assert use.sum()==3
                C[i,j,x,y]=C[j,i,y,x]=(X[use,:,i]*X[use,:,j]).mean()
    return pol,C
def classical(r,D):
    return 1-D**2/(1+np.sqrt(np.maximum(0.,1-r*r-D*D)))
def full(r,D):
    if not D:return 1.
    if not r:return np.sqrt(1-D**2)
    # Hold expression for the all-axis test to a separate quadrature.
    from scipy.integrate import quad
    upper=min(1,D/np.sqrt(1-r*r))
    F=lambda x:np.sqrt(max(0.,1-x*x))
    val=quad(lambda t:F(t)*D*D*r*r/np.hypot(D,r*t)**3,0,upper,
             epsabs=2.e-13)[0]
    return val+(1-r*r)*F(upper)
def compute():
    items=[];summary=[]
    for t,X,W in get():
        n=X.shape[1];V,C=getm(X,W)
        for i,j in itertools.permutations(range(20),2):
            if (i-j)%3==0:continue
            v=abs(V[i]);r=abs(V[j])
            xy=np.linalg.norm(C[i,j],axis=1)
            for a,d in zip(('X','Y','opt'),(*xy,np.linalg.norm(C[i,j],2))):
                ok=d*d+max(v,r)**2<=1
                # Ignore the r and v angle relation beyond necessary margins
                raw=classical(r,d)
                tilted=raw if ok else None
                allm=full(r,d)if ok else None
                items.append([t,i,j,int(abs(i-j)==1),a,n,v,r,d,int(ok),tilted,allm,
                              v-tilted if ok else None,v-allm if ok else None,v-raw])
    save('screen','t path marker adjacent axis shots V r D necessary one all diff_one diff_all relaxed',items)
    for close in [1,0]:
        for a in ['X','Y','opt']:
            part=[z for z in items if z[4]==a and z[3]==close]
            ok=[z for z in part if z[9]]
            for ix in [12,13]:
                top=max(ok,key=lambda r:r[ix])
                summary.append([close,a,ix,len(part),len(ok),sum(x[ix]>0 for x in ok),top[0],top[1],top[2],top[ix],max(x[-1]for x in part)])
    save('screen_results','adjacent axis bound count retained positive best_t path marker best_gap relaxed',summary)
    for row in summary[:6]:print(row)
if __name__=='__main__':compute()
