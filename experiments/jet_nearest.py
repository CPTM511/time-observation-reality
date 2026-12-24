"""Known Gaussian-noise design sensitivity only. Every fitted competitor is rechecked as explicit nonnegative masses.
No use of projection solver convergence to infer an upper bound on power.
"""
from jet_dual import *
from scipy.special import ndtr,ndtri
from math import hypot
@lru_cache
def inputs():
    return [v['fit']for v in json.load(open("jet_fit.json"))["data"][:2]]
def plan(key,corner=0):
    inp=inputs()[key]
    loc=np.subtract(inp['pos'],center)
    loc[0]*=2*key-1
    return (loc,inp['flux'],inp['amp_error']) if corner==0 else (np.array([1.5,0.]),[55.,50.][key],inp['amp_error'])
def find(key,R,H,fixed,corner=0):
    K,w,yy,P,C,G,p,g=model(key,R,H)
    t,amp,se=plan(key,corner)
    # Include the fitted alternative location, which need not be a grid node
    p=np.exp(1j*(K@t))
    g=(C@(w*p.conj())).real
    G=np.block([[G,g[:,None]],[g[None,:],np.array([[1.]])]])
    g=np.r_[g,1.]
    P=np.vstack((P,t))
    n=len(P)
    # Free flux: positive amplitude with one moment constraint.
    # Fixed: additionally constrain mass, all in units of the design flux.
    q=-g
    M=sp.csc_matrix(np.triu(G+np.eye(n)*1e-10))
    settings=clarabel.DefaultSettings()
    settings.verbose=False;settings.tol_gap_abs=1e-9
    out=[]
    for j in range(-20,21):
        d=j/8.
        if d>=t[0]:x=np.eye(1,n,k=n-1).ravel();status='point'
        else:
            A=sp.vstack([-sp.eye(n),sp.csc_matrix((P[:,0]-d)[None,:])],format="csc")
            b=np.zeros(n+1)
            cones=[clarabel.NonnegativeConeT(n+1)]
            if fixed:
                cones.append(clarabel.ZeroConeT(1))
                A=sp.vstack((A,sp.csc_matrix(np.ones((1,n)))),format='csc')
                b=np.r_[b,1.]
            cv=clarabel.DefaultSolver(M,q,A,b,cones,settings).solve()
            status=str(cv.status)
            x=np.maximum(0.,np.round(cv.x,9))
            x[x<1e-6]=0.
            assert x.sum()>0
            if x@(P[:,0]-d)>-1e-10:
                x[0]+=(x@(P[:,0]-d)+1e-9)/(d-P[0,0])
            if fixed:x=x/x.sum()
        mean=x@P/x.sum()
        assert np.all(x>=0) and mean[0]<d+1e-12
        dw=1-2*g@x+x@(G@x)
        out.append(dict(th=d,mean=mean.tolist(),norm=amp/se*math.sqrt(max(dw,0)),mic=amp*x.sum(),weights=x,status=status))
    return out,P
def compact(key,R,H,entry,P,corner):
    K,w,yy,*rest=model(key,R,H)
    t,amp,se=plan(key,corner)
    i=entry['weights']>0
    X=P[i];q=entry['weights'][i]
    ph=np.exp(1j*K@t)
    r=ph.copy()
    for u,v in zip(q,X):r-=u*np.exp(1j*K@v)
    val=amp/se*math.sqrt(w@abs(r)**2)
    assert abs(val-entry['norm'])<1e-5
    out={k:v for k,v in entry.items() if k!='weights'}
    out.update(norm=val,points=np.column_stack([X,q*amp]).tolist(),target=[*t,amp,se])
    return out
def pairs(R,H,fixed,corner=0):
    (a,p),(b,q)=[find(k,R,H,fixed,corner)for k in (0,1)]
    ans=[]
    for cap in (0.,.25,.5,.75,1.,1.25,1.5,1.75,2.,2.25,2.5):
        dist,i,j=min((hypot(u['norm'],v['norm']),i,j)for i,u in enumerate(a)for j,v in enumerate(b) if u['th']+v['th']<=cap)
        ea=compact(0,R,H,a[i],p,corner)
        eb=compact(1,R,H,b[j],q,corner)
        ds=hypot(ea['norm'],eb['norm'])
        assert abs(ds-dist)<2e-5 and ea['mean'][0]+eb['mean'][0]<=cap+1e-10
        ans.append(dict(cap=cap,distance=ds,power_upper=ndtr(ds+ndtri(.05)),sigma_80=ds/(ndtri(.95)+ndtri(.80)),epochs=[ea,eb]))
    return ans
def run():
    out={}
    for R,H in [(4,2),(6,3),(3,1.5)]:
        for fixed in [False,True]:
            out[str((R,H,fixed))]=pairs(R,H,fixed)
    return out
if __name__=='__main__':print(json.dumps(run()))
