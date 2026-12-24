"""Turn one searched profile into a rational certificate in the vacuum plane wave.
No authors' code. Only discovery depends on numerical optimization.
"""
import json,sys
from wave_power import obj,l,masks,np,inside
from pathlib import Path
def make(z,places=5,report=False):
    r=z['r'];U,X,Y,v,a,b,F,err=obj(np.array(z['y']),r,z['margin'],True)
    u=np.r_[1+a[:l],1-a[l:]]
    if r==7:u[np.where(masks==59)[0][0]]=1.025
    scale=10**places
    rnd=lambda u:np.rint(u*scale)/scale
    u,X,Y,v=map(rnd,[u,X,Y,v])
    def diff(w):return w[:,None]-w
    with np.errstate(divide='ignore',invalid='ignore'):
        cost=diff(X)**2/diff(u)+diff(Y)**2/diff(u**r)
    arrivals=cost[:l,l:]+v
    lo=np.where(inside,arrivals,-np.inf).max(1);hi=np.where(1-inside,arrivals,np.inf).min(1)
    M=np.where(diff(u[:l])>0,cost[:l,:l],1.e10)
    def assign(m):
        q=lo.copy()+m
        for j in np.argsort(-u[:l]):
            q[j]=max(q[j],np.max(q-M[:,j])+m)
        return q
    zmin,zmax=0.,1.
    for _ in range(38):
        m=(zmin+zmax)/2
        if np.all(assign(m)<hi-m):zmin=m
        else:zmax=m
    assert zmin>1/scale,(places,zmin,min(hi-lo),masks[np.argmin(hi-lo)])
    q=assign(zmin*.97)
    if report:print('margin',zmin,'Vmax',q.max(),'U',u.min(),u.max(),file=sys.stderr)
    V=np.r_[q,v]
    cells=[[int(t) for t in row] for row in np.rint(np.stack([u,V,X,Y]).T*scale)]
    probes={str(int(m)):c for m,c in zip(masks,cells[:l])}
    probes['0']=[scale,0,20*scale,0]
    probes['63']=[scale,max(50,round(q.max()+10))*scale,0,0]
    return dict(type='synthetic P6 in a four-dimensional vacuum plane wave',power=r,
        units=scale,columns='u,V=2v,x,y',anchors=cells[l:],witnesses=probes)
if __name__=='__main__':
    args=list(map(int,sys.argv[1:]));r=args[0] if args else 7
    z=next(y for y in json.loads(Path(__file__).with_name('wave_route.json').read_text()) if y['r']==r)
    print(json.dumps(make(z,args[1] if len(args)>1 else 5,True),indent=2))
