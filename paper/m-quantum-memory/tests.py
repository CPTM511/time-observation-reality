"""Exploratory cross-fit direct tests, under independent multinomial programs.
See analysis-plan. Raw records are outcome regrouped; actual programs are restored.
All matrix certificates can be rechecked from the direction and source files."""
from estimate import *
from scipy.linalg import cho_factor,cho_solve,eigvalsh
limit=log(2000/.05)
levels=[.0625,.125,.25,.5,1.]
keep=(~fixed).copy()
keep[-1]=True
Q=pauli[keep]
tp_sign=np.array([(-1)**((i==1)+(j==1))for i,j,k,l in np.ndindex((4,)*4)])[keep]
QT=Q*tp_sign[:,None,None]
assert max(np.max(abs(pt(x)-y)) for x,y in zip(Q,QT))==0
local=np.array([[*(((-1)**(p%2)*int(p//2==i))for i in range(3)),1]for p in range(6)])
allframe=reduce(np.kron,[local]*4)/4
G=np.ascontiguousarray(np.stack([regroup(unselect(v)).reshape(-1)for v in allframe[:,keep].T],axis=1))
assert G.shape==(1296,205)
assert np.max(abs(G.reshape(324,4,205).sum(axis=1)[:,:-1]))==0
def fit(p,w):
    C=G.T@(w[:,None]*G)
    V=cho_solve(cho_factor(C),np.eye(C.shape[0]))
    coeff=V@(G.T@(w*p))
    return V,coeff
def dual(coeff,V,obs,iters=165):
    # Optimize h>=0 on train ONLY. Statistical validity requires feasibility,
    # not optimality. Each iterate gives the minimum weighted-variance representation.
    a=eigvalsh(V,subset_by_index=[204,204])[0]/16
    x=np.zeros((16,16),complex);y=x
    for k in range(iters):
        b=decomp(y,obs)/16
        z=pos(y-mat(coeff+V@b,obs)/(16*a))
        y=z+(k/(k+3))*(z-x)
        x=z
    return herm(x)
def evaluate(f,H,R,n,cases,train,test):
    rows=[]
    kind=cases[2]
    # Rounding budget for expectation upper bound per set of programs.
    if kind=='early':
        a=f.reshape(18,18,2,2)
        eps=(abs(a[:,:,:,1]-a[:,:,:,0]).sum()+abs(a[:,:,:,0].sum(axis=1)).sum())
    else:
        b=np.zeros(205)
        if H is not None:b=-decomp(H,QT if kind=='ppt'else Q)/16
        eps=np.sum(abs(G.T@f-b))
        if H is not None:eps+=max(0,-np.linalg.eigvalsh(H)[0])
    if np.max(abs(f))<1e-12:
        f=np.zeros_like(f)
    cap=1/max(1.,-np.min(f)/.97)
    eps=eps+1e-8*(1+np.max(abs(f)))
    for r in levels:
        scale=cap*r
        x=scale*f
        assert x.min()>-1.
        ell=n*(test@np.log1p(x)-scale*eps)
        osc=np.ptp(x.reshape(324,4),axis=1).sum()
        rad=max(0,ell-limit)/(n*osc) if osc else 0.
        rows.append([*cases,r,scale,train@x,test@x,ell,limit,osc,scale*eps,rad])
    return rows
def split(a,n,rng):
    t=np.array([rng.multivariate_hypergeometric(s,int(n//2),method='marginals')for s in a.reshape(-1,4)])
    return t.reshape(-1)/(n/2),(a.reshape(-1)-t.reshape(-1))/(n/2)
def witnesses(p):
    early=p.reshape(18,18,2,2)[:,:,0,:].sum(axis=-1)
    mu=early.mean(axis=1,keepdims=True)
    r=(early-mu)/np.maximum(mu*(1-mu),.0001)
    yield ('early','pooled',np.stack([r*(1-mu),-r*mu],axis=2).repeat(2,axis=2).reshape(-1),None)
    for name,w in [('uniform',np.full(len(p),4.)),('smooth',1/(.98*p+.005)),
                   ('counts',1/(.999*p+.00025))]:
        V,x=fit(p,w)
        yield ('axes',name,w*(p-G@x),None)
        for key,obs in [('psd',Q),('ppt',QT)]:
            h=dual(x,V,obs)
            b=decomp(h,obs)/16
            f=-w*(G@(V@b))
            yield (key,name,f,h)
            if name=='uniform' and key=='ppt':
                H=pos(-pt(project(mat(x,Q)/16)))
                b=decomp(H,obs)/16
                v=-w*(G@(V@b))
                s=max(0,p@v)/max(1e-18,p@(v*v))
                yield ('ppt','projected',v*s,H*s)
def analyze():
    rng=np.random.default_rng(170410)
    rows=[];top=[];directions=[];effects=[]
    for k,name in enumerate(names):
        p,q=split(raw[k],N[k],rng)
        n=int(N[k]/2)
        results={}
        for fold,(tr,te)in enumerate(((p,q),(q,p))):
            for key,lab,f,H in witnesses(tr):
                u=evaluate(f,H,None,n,[name,fold,key,lab],tr,te)
                rows+=u
                for val in u:
                    pair=(val[-1],val[8])
                    if key not in results or results[key][0]<pair:
                        results[key]=(pair,val,f,H)
        s=[]
        for key in ['early','axes','psd','ppt']:
            _,v,f,h=results[key]
            top.append(v)
            s.append((round(v[8],2),round(v[-1]*100,5)))
            for a,t in enumerate(f):
                directions.append([name,key,a,t*v[5]])
            if h is not None:
                for i in range(16):
                    for j in range(i,16):
                        z=h[i,j]*v[5]
                        effects.append([name,key,i,j,z.real,z.imag])
        print(name,s,flush=True)
    fields='time fold hypothesis train_method proportion scale train_score test_score logE threshold oscillation slack radius'
    write('all_tests',fields,rows)
    write('test_summary',fields,top)
    write('directions','time hypothesis index weight',directions)
    write('effects','time hypothesis i j real imag',effects)
if __name__=='__main__':analyze()
