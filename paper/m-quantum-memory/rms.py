"""Exact primal/dual enclosures under a second loss, RMS over *all* cells.
All decimals in CSV are display only; exact squared values are stored."""
from exact import *
idx=[subs.index(tuple(int(i==j)for i in range(4)))for j in range(4)]
A=L.reshape(324,14,-1)[:,idx].reshape(1296,204)
def build(k,q,sample=None):
    import clarabel
    from scipy import sparse
    from minimax import expand,basis_lower
    n=int(N[k]);b=4*raw[k].ravel()/n-1 if sample is None else 4*sample.ravel()-1
    B=A.astype(float)
    H=sparse.csc_matrix(2*B.T@B);g=-2*B.T@b
    V=basis_lower(np.eye(32))
    T=sparse.csc_matrix(-np.vstack([basis_lower(frame*sgn[:,None,None]**j).T for j in range(q+1)]))
    args=clarabel.DefaultSettings();args.verbose=False;args.max_threads=1
    args.tol_gap_abs=args.tol_gap_rel=args.tol_feas=1e-11
    sol=clarabel.DefaultSolver(H,g,T,np.tile(V,q+1),[clarabel.PSDTriangleConeT(32)]*(q+1),args).solve()
    c=np.array(sol.x);Z=[expand(r)for r in np.array(sol.z).reshape(-1,528)]
    den=10**13
    x=np.rint(c*den).astype(np.int64)
    a=den
    for j in range(q+1):
        u=np.einsum('i,ijk->jk',x*sgn**j,frame)
        a=max(a,int(np.ceil(-np.linalg.eigvalsh(u)[0]))+10)
    ws=[]
    for W in Z:
        z=np.rint(W*den).astype(np.int64)
        z+=np.eye(32,dtype=np.int64)*max(0,int(np.ceil(-np.linalg.eigvalsh(z)[0]))+10)
        ws.append(z.tolist())
    return {'den':int(a),'x':x.tolist(),'weights':ws,'weighted_den':den}
def verify(k,q,data):
    a,e=data['den'],data['weighted_den']
    x=np.array(data['x'],dtype=np.int64)
    assert 0<a<10**14 and 0<e<10**14 and max(abs(x))<=a
    n=int(N[k]);b=4*raw[k].ravel()-n
    # v/(n*a) is a dual test vector; it need not be feasible as a primal.
    v=(A@x).astype(object)*n-b.astype(object)*a;v=np.array(list(map(int,v)),object)
    # __matmul__ with object v and np.int64 in A can silently truncate. Force Python ints.
    g=np.array(A.T.tolist(),object)@v
    assert len(data['weights'])==q+1
    R=[2*int(t)*e for t in g]
    D=0
    for j,w in enumerate(data['weights']):
        assert strict(w)
        C=np.einsum('i,ijk->jk',x*sgn**j,frame)+np.eye(32,dtype=np.int64)*a
        assert strict(C)
        D+=sum(t[l]for l,t in enumerate(w))
        assert sum(abs(z)for t in w for z in t)<2**61
        Q=np.einsum('ijk,jk->i',frame,np.array(w,np.int64))*sgn**j
        R=[r-int(t)*n*a for r,t in zip(R,Q)]
    unit=16*1296
    V=sum(int(t)**2 for t in v)
    hi=F(V,(n*a)**2)
    lo=-hi-F(2*sum(int(t)*int(u)for t,u in zip(v,b)),n*n*a)-F(D,e)-F(sum(map(abs,R)),n*a*e)
    assert 0<lo<=hi
    return lo/unit,hi/unit
def run():
    loc=base/'rms-certificates'
    if '--build'in sys.argv:loc.mkdir(exist_ok=True)
    rows=[]
    for k,t in enumerate(names):
        y=[]
        for q in [0,1]:
            path=loc/f'{k}{q}.json'
            if '--build'in sys.argv:
                d=build(k,q);verify(k,q,d);path.write_text(json.dumps(d,separators=(',',':'))+'\n')
            lo,hi=verify(k,q,json.loads(path.read_text()))
            y.append([lo,hi])
            rows.append([t,q,str(lo),str(hi),sqrt(lo),sqrt(hi),sqrt(hi)-sqrt(lo)])
        print(k,'gap',y[1][0]>y[0][1],*[np.round([sqrt(x)for x in u],10)for u in y],flush=True)
    write('rms','time ppt square_lo square_hi rms_lo rms_hi width',rows)
if __name__=='__main__':run()
