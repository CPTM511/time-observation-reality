"""GWTC-5.0. Transform released posterior draws, no new event likelihoods.
Source and terms in catalog.md. Columns preserved in original order."""
from inputs_gw import *
import json
from scipy.integrate import quad
from scipy.stats import ks_2samp,qmc
from scipy.optimize import linprog
from itertools import combinations
raw=base/'data'
omega=.3065
cols=['H0','Xi0','n','gamma']
Z=np.array([.01,.025,.05,.1,.15,.2,.3,.4,.5,.6,.8,1.,1.25,1.5,2.])
def label(tag):
    return ('spectral'if 'icarogw'in tag else 'DES')+('_wide'if 'wide'in tag else '_narrow')
def export(tags):
    raw.mkdir(exist_ok=True);records=[]
    for tag in tags:
        key=label(tag)
        f=source/('GW5-'+tag)
        assert checksum(f,'md5')==hashes5[tag]
        a=json.loads(f.read_bytes())
        pri=a['priors'];d=a['posterior']['content']
        for name,limits in zip(cols,[(10,120)if 'wide'in tag else (65,77),(.435,10),(.1,10)]):
            x=pri[name]
            if x['__name__']!='Uniform':raise ValueError(x)
            assert np.allclose([x['kwargs'][k]for k in ['minimum','maximum']],limits)
        if 'Om0'in d:assert np.allclose(d['Om0'],omega)
        X=np.array([d[k]for k in cols],float).T.copy()
        assert np.isfinite(X).all()
        print('verified',key,'priors and columns',flush=True)
        target=raw/(key+'.npz');np.savez_compressed(target,**dict(zip(cols,X.T)))
        rec=[key,tag,len(X),checksum(f,'sha256'),hashlib.sha256(X.astype('<f8').tobytes()).hexdigest()]
        print('extracted',key,len(X),flush=True)
        records.append(rec)
    if len(tags)==4:save('extraction','id original draws source_sha256 columns_sha256',records)
def get(key):
    with np.load(raw/(key+'.npz'),allow_pickle=False)as a:
        X=np.column_stack([a[k]for k in cols])
    p=out/'extraction.csv'
    if p.exists():
        expected={row['id']:row['columns_sha256']for row in csv.DictReader(p.open())}
        assert hashlib.sha256(X.astype('<f8').tobytes()).hexdigest()==expected[key]
    return X
def expansion(z,om=omega):return np.sqrt(om*(1+z)**3+1-om)
def coords(z,om=omega):
    return np.array([quad(lambda u:1/expansion(u,om),0,t,epsabs=1e-13,epsrel=1e-13)[0]for t in z])
def heights(X,z=Z):
    _,v,n,_=X.T
    g=(1-v[:,None])*np.expm1(-np.log1p(z)*n[:,None])
    return np.log1p(g)
def bands(x):
    return np.quantile(x,[.05,.1585,.5,.8415,.95]).tolist()
def weighted(x,w):
    i=np.argsort(x)
    return np.interp([.1585,.5,.8415],(np.cumsum(w[i])-.5*w[i])/w.sum(),x[i])
def distance(H,t):
    n=len(t)
    res=np.zeros(len(H))
    for i,j,k in combinations(range(n),3):
        a=(t[k]-t[j])/(t[k]-t[i])
        np.maximum(res,H[:,j]-a*H[:,i]-(1-a)*H[:,k],out=res)
    drop=np.amax(np.maximum.accumulate(H,axis=1)-H,axis=1)
    inc=np.maximum(drop,res)*.5
    return np.maximum(-np.min(H,axis=1),inc),inc,.5*res
def lp(y,t,q):
    m=len(y)
    D=np.diff(np.eye(m),axis=0)/np.diff(t)[:,None]
    a=-np.diff(D,axis=0)
    if q<=1:a=np.vstack([a,-D])
    A=np.vstack([np.c_[a,np.zeros(len(a))],
                 np.c_[np.eye(m),-np.ones(m)],np.c_[-np.eye(m),-np.ones(m)]])
    b=np.r_[np.zeros(len(a)),y,-y]
    c=np.r_[np.zeros(m),1]
    sol=linprog(c,A_ub=A,b_ub=b,bounds=[(0 if q==0 else None,None)]*m+[(0,None)],
         method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert sol.success
    return sol.fun
def audit():
    R=np.random.default_rng(20261223);rows=[]
    for n in [4,7,15]:
        t=np.sort(R.uniform(-5,1,n))
        A=R.standard_normal(size=(28,n))
        X=np.column_stack([np.ones(12),R.uniform(.435,10,12),R.uniform(.1,10,12),np.ones(12)])
        H=np.vstack([A,heights(X,Z[:n])])
        for q,w in enumerate(distance(H,t)):
            for j,(y,u)in enumerate(zip(H,w)):
                v=lp(y,t,q);rows.append([n,q,j,u,v,abs(u-v)])
    err=max(x[-1]for x in rows)
    assert err<2.e-8,err
    print('LP error',err,flush=True)
    save('check_convex','m q draw formula optimum error',rows)
def parameters(X):
    H,v,n,g=X.T
    aa=heights(X,np.array([.1,.5,1.]))
    return dict(H0=H,Xi0=v,n=n,gamma=g,initial_slope=n*(v-1),
                ratio01=np.exp(aa[:,0]),ratio05=np.exp(aa[:,1]),ratio1=np.exp(aa[:,2]))
def compare(keys):
    rows=[];qs=[];over=[];ids=[]
    for key in keys:
        X=get(key)
        H,v,n,g=X.T
        for k,w in parameters(X).items():
            corr=[np.corrcoef(u,w)[0,1]for u in [H,v,n,g]]
            rows.append([key,len(X),k,*bands(w),*corr])
        for model,W in [('published',np.ones(len(H))),('logXi',1/v),('logn',1/n),('both',1/(v*n))]:
            for k,w in parameters(X).items():
                qs.append([key,model,k,*weighted(w,W),sum(W[v>1])/sum(W),sum(W)**2/sum(W**2)])
        if 'narrow'in key:continue
        Z0=X[(H>=65)&(H<=77)]
        obj=key.replace('wide','narrow')
        if obj not in keys:continue
        cmp=parameters(get(obj))
        for k,w in parameters(Z0).items():
            t=cmp[k]
            d=ks_2samp(w,t,method='asymp').statistic
            over.append([key,k,len(X),len(w),len(t),np.median(w),np.median(t),d])
    save('parameters','id draws parameter q05 q1585 q50 q8415 q95 rho_H0 rho_Xi0 rho_n rho_gamma',rows)
    save('tilt','id prior parameter q1585 q50 q8415 mass_Xi_above1 ESS',qs)
    save('overlap','id parameter wide conditioned narrow median_conditioned median_narrow cdf_gap',over)
def shape(keys):
    results=[];profiles=[];stability=[]
    for key in [*keys,'box_prior']:
        if key=='box_prior':
            u=qmc.Sobol(2,scramble=True,seed=20261223).random_base2(15)
            X=np.column_stack([np.full(len(u),70.),.435+9.565*u[:,0],.1+9.9*u[:,1],np.zeros(len(u))])
        else:X=get(key)
        h=heights(X);H,v,n,_=X.T
        xi=np.exp(h);chi=coords(Z)
        der=n[:,None]*(v[:,None]-1)*np.exp(-np.log1p(Z)*(1+n[:,None]))/xi
        rate=der*expansion(Z)*chi
        for i,z in enumerate(Z):
            profiles.append([key,z,*bands(xi[:,i]),*bands(rate[:,i]),np.mean(np.abs(h[:,i])>.1)])
        for om in [.25,omega,.36]:
            t=np.log(coords(Z,om))
            for top in ([.2,.5,1.,2.]if om==omega else [1.]):
                p=Z<=top
                for q,a in enumerate(distance(h[:,p],t[p])):
                    freq=[np.mean(a>e)for e in [1.e-10,.005,.01,.02,.05,.1]]
                    results.append([key,om,top,int(sum(p)),q,len(a),*bands(a),*freq])
                    if om==omega and top==1. and q==2:
                        print(key,'free',np.round(bands(a),5),np.round(freq,4))
                        for model,W in [('published',np.ones(len(n))),('logXi',1/v),('logn',1/n),('both',1/(v*n))]:
                            stability.append([key,model,*weighted(a,W),sum(W[a>.01])/sum(W),sum(W[a>.05])/sum(W)])
    save('geometry','id Omega_m max_z points drift count q05 q1585 q50 q8415 q95 positive gt005 gt01 gt02 gt05 gt10',results)
    save('shape_prior','id prior q1585 q50 q8415 gt01 gt05',stability)
    names='q05 q1585 q50 q8415 q95'
    save('profile','id z '+names+' '+' '.join('rate_'+s for s in names.split())+' mass_abs_log_gt_10pct',profiles)
if __name__=='__main__':
    tags=[tag for tag in hashes5 if '--two'not in sys.argv or 'icarogw'in tag]
    keys=list(map(label,tags))
    if '--extract'in sys.argv:export(tags)
    compare(keys)
    shape(keys)
    audit()
