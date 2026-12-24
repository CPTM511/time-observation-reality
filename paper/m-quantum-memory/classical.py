"""Verify explicit multi-time models by integer arithmetic.
MM: a lottery over channels. CM: an instrument followed by a channel.
The verifier does not call a solver. Files store rows in X,Y,Z,I Pauli order."""
from exact import *
from math import lcm
tokens=[i for i in range(16)if i%4==3]
sel=[(i*4+j)*16+4*k+l for i,j,k,l in words]
def form(a,b):
    M=np.kron(sig[a].T,sig[b])
    return np.block([[M.real,-M.imag],[M.imag,M.real]]).astype(int)
S=np.array([form(a,b)for a,b in np.ndindex(4,4)],dtype=object)
def positive(z):
    M=sum(a*H for a,H in zip(z,S)).tolist()
    for h in range(1,9):
        if fmpz_mat([row[:h]for row in M[:h]]).det()<=0:return False
    return True
def verify(k,mm,data):
    x,y=(np.array(data[tag],dtype=object) for tag in ['x','y'])
    dx,dy=int(data['dx']),int(data['dy'])
    assert x.shape==y.shape and x.shape[1]==16 and dx>0 and dy>0
    assert (x[:,tokens].sum(axis=0)==[0,0,0,dx]).all()
    assert (y[:,tokens]==[0,0,0,dy]).all()
    if mm:assert (x[:,tokens[:3]]==0).all()
    for z in [*x,*y]:
        assert all(type(i)==int for i in z) and positive(z)
    c=(x.T@y).ravel()[sel]
    n=int(N[k])
    p=dx*dy
    v=n*(L.astype(object)@c)-p*rhs(k).astype(object)
    t=F(max(v),4*n*p)
    return t
def product_bound(k):
    # Fixed memoryless channel after the intermediate reset.
    P=archive[k].transpose(2,3,0,1,4,5).reshape(18,36,2)
    n=P.sum(-1);a=P[:,:,0]
    x=abs(n[:,:,None]*a[:,None,:]-n[:,None,:]*a[:,:,None])
    y=n[:,:,None]+n[:,None,:]
    i,j,r=np.unravel_index(np.argmax(x/y),x.shape)
    b=F(int(x[i,j,r]),int(y[i,j,r]*N[k]))
    return b,[i,j,r,*P[i,j],*P[i,r]]
def run():
    lab=base/'classical-certificates'
    rows=[];pm=[]
    for k,nm in enumerate(names):
        fun=base/'integer-certificates'/f'{k}0.json'
        lo,h,_=check(k,0,json.loads(fun.read_text()))
        b,d=product_bound(k)
        pm.append([nm,str(b),float(b),*d])
        for f in sorted(lab.glob(f'{k}-*.json')):
            _,tag,sz=f.stem.split('-')
            data=json.loads(f.read_text())
            assert len(data['x'])==int(sz) and tag in ('MM','CM')
            v=verify(k,tag=='MM',data)
            assert v>=lo
            rows.append([nm,tag,sz,str(v),float(v),float(lo),float(v-lo),v==lo,b>v])
            print(nm,tag,sz,'exact' if v==lo else 'upper',float(v),'product excluded here?',b>v)
    write('products','time lower value i j r hits1 misses1 hits2 misses2',pm)
    write('classical','time class labels fraction upper all_lower gap exact product_excluded_at_upper',rows)
if __name__=='__main__':run()
