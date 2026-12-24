"""Convert a numerical trial to explicit rational coordinates of a P6 order. v stored as V=2v.
The solver is used only for discovery. wave_verify.py checks without these dependencies.
"""
from wave_seek import np,json,sys,obj,l,masks,inside
from pathlib import Path
def convert(path,places=6):
    z=json.loads(Path(path).read_text())
    _,X,Y,v,a,b,F,_=obj(np.array(z['y']),z['p'],z['r'],z['margin'],True)
    x=X.copy();y=Y.copy()
    u=np.r_[a[:l],-a[l:]];b=np.r_[b[:l],-b[l:]]
    for j,i in [(31,28),(51,3),(62,26)]:
        m=np.where(masks==j)[0][0];n=np.where(masks==i)[0][0]
        u[m]=u[n];b[m]=b[n];x[m]=x[n]+.013;y[m]=y[n]+.007
    D=10**places
    r=lambda v:np.rint(v*D)/D
    u,b,x,y,v=map(r,[u,b,x,y,v])
    def delta(t):return t[:,None]-t
    with np.errstate(invalid='ignore',divide='ignore'):
        cost=delta(x)**2/delta(u)+delta(y)**2/delta(b)
    F=cost[:l,l:]+v
    lo=np.where(inside,F,-np.inf).max(1);hi=np.where(1-inside,F,np.inf).min(1)
    M=np.where(delta(u[:l])>0,cost[:l,:l],1.e12)
    def assign(marg):
        q=lo.copy()+marg
        for j in np.argsort(-u[:l]):
            q[j]=max(q[j],np.max(q-M[:,j])+marg)
        return q
    q=assign(.002)
    out=hi-q
    if min(out)<.002:
        print('bad',[(int(masks[i]),out[i],hi[i]-lo[i]) for i in np.where(out<.002)[0]],file=sys.stderr)
        print([(int(masks[j]),int(masks[i])) for i,j in zip(*np.where((lo[:,None]-hi[None,:]>M)))],file=sys.stderr)
        raise ArithmeticError
    V=np.r_[q,v]
    y0=np.argmin(u[:l])
    cells=[[int(t) for t in row] for row in np.rint(np.stack([u,b,V,x,y]).T*D)]
    ol={str(int(m)):z for m,z in zip(masks,cells[:l])}
    ol['0']=[cells[y0][0],cells[y0][1],0,40*D,0]
    ol['63']=[cells[y0][0],cells[y0][1],100*D,0,0]
    return dict(type='synthetic P6 in 3+1 dimensions',units=D,columns='u,B(u),2v,x,y',anchors=cells[l:],witnesses=ol)
if __name__=='__main__':
    print(json.dumps(convert('wave_hit.json',int(sys.argv[1]) if len(sys.argv)>1 else 6),indent=2))
