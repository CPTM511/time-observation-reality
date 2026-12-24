"""Continuation of a synthetic realization towards a simpler power law; floating-point search only."""
from wave_power import np,minimize,obj,n,l,json,masks,inside,sys
def search(y0,r,margin=.002,limit=4500):
    res=minimize(obj,y0,args=(r,margin),method='L-BFGS-B',jac=True,bounds=[(-7.,1.8)]*l+[(-7.,-.01)]*6+[(-6,6)]*(2*n+6),options={'maxiter':limit,'ftol':5.e-25,'gtol':1.e-15,'maxcor':32})
    U,X,Y,v,a,b,F,err=obj(res.x,r,margin,True)
    lo=np.where(inside,F,-np.inf).max(1);hi=np.where(1-inside,F,np.inf).min(1)
    def d(w):return w[:l,None]-w[:l]
    with np.errstate(invalid='ignore',divide='ignore'):hif=d(X)**2/d(a)+d(Y)**2/d(b)
    I,J=np.where((lo[:,None]-hi[None,:]+margin*.5>=hif)&(d(a)>0))
    print(float(r),res.nit,margin,'bad',int(sum(err>=margin)),'worst',float(err.max()-margin),'chain conflicts',len(I),file=sys.stderr,flush=True)
    return dict(r=r,y=res.x.tolist(),margin=margin,tight=float(margin-err.max()),failed_chains=list(zip(map(int,masks[I]),map(int,masks[J]))))
def follow(z,route):
    out=[]
    for r in route:
        hit=search(z['y'],r)
        if hit['tight']<1.e-5:
            hit=search(z['y'],r,margin=.0002,limit=9000)
        if hit['tight']<1.e-7:break
        out.append(hit)
        z=hit
    return out
if __name__=='__main__':
    z=json.load(open('wave_power_hit.json'))
    print(json.dumps(follow(z,[16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1.5,1.25,1.1,1.05,1.01])))
