"""Posterior contraction diagnostic, conditional on a common likelihood
and prior proportionality. Reads compressed columns or derives from original."""
from catalog import *
def small(a):
    return [a['__name__'],{k:v for k,v in a['kwargs'].items()if k not in ['name','latex_label','unit']}]
def extract(tags):
    by={};rows=[]
    for tag in tags:
        key=label(tag)
        f=source/('GW5-'+tag)
        assert checksum(f,'md5')==hashes5[tag]
        a=json.loads(f.read_bytes())
        d=a['nested_samples']['content']
        Y=np.column_stack([d[k]for k in cols+['weights']]).astype('<f8')
        assert np.isfinite(Y).all() and np.min(Y[:,-1])>=0
        assert abs(sum(Y[:,-1])-1)<1e-7
        np.savez_compressed(raw/('ns_'+key+'.npz'),X=Y)
        by[key]=a['priors']
        rows.append([key,a['log_evidence'],a['log_evidence_err'],a['sampler'],
                     a['sampler_kwargs'].get('nlive'),len(Y),hashlib.sha256(Y.tobytes()).hexdigest()])
    for key in by:
        first=by[key];second=by[key.split('_')[0]+'_wide']
        assert set(first)==set(second)
        diff=[k for k in first if first[k]!=second[k]and k!='H0']
        assert not diff,(key,diff)
    save('nested','id logZ error sampler nlive count checksum',rows)
def wdiff(u,v,w,z):
    X=np.r_[u,v]
    W=np.r_[w/w.sum(),-z/z.sum()]
    a=np.argsort(X);m=X[a]
    y=np.cumsum(W[a])[np.r_[m[:-1]!=m[1:],True]]
    u=m[np.r_[m[:-1]!=m[1:],True]]
    cut=u[np.argmax(abs(y))]
    return max(abs(y)),cut
def summary(X):
    w=X[:,-1]
    k=w>0
    X=X[k,:-1];w=w[k]
    w=w/w.sum()
    ids=Z<=1
    r=distance(heights(X,Z[ids]),np.log(coords(Z[ids])))[-1]
    return w,{**parameters(X),'gap':r}
def calc(keys):
    idx={u['id']:u for u in csv.DictReader((out/'nested.csv').open())}
    stats=[];diag=[];details=[];part=[]
    for run in sorted(set(z.split('_')[0]for z in keys)):
        tbl=[]
        for case in ['wide','narrow']:
            label=run+'_'+case
            e=idx[label]
            data=np.load(raw/('ns_'+label+'.npz'),allow_pickle=False)['X']
            assert hashlib.sha256(data.astype('<f8').tobytes()).hexdigest()==e['checksum']
            tbl.append((data,float(e['logZ']),float(e['error'])))
        (W,v,s),(N,u,r)=tbl
        R=W[(W[:,0]>=65)&(W[:,0]<=77)]
        prob=R[:,-1].sum()/W[:,-1].sum()
        obs=u-v;implied=np.log(prob*110/12)
        w,f=summary(R);z,g=summary(N)
        a,b=summary(W)
        print(run,'prior overlap',prob,obs,implied,'delta',obs-implied)
        stats.append([run,prob,obs,implied,obs-implied,np.hypot(s,r),1/(w@w),1/(z@z)])
        for k in f:
            for title,p,d in [('wide',a,b),('conditioned',w,f),('narrow',z,g)]:
                details.append([run,title,k,*weighted(d[k],p),p[d['Xi0']>1].sum(),p[d['gap']>.01].sum()])
            difference,cut=wdiff(f[k],g[k],w,z)
            p=w[f[k]<=cut].sum()
            q=z[g[k]<=cut].sum()
            assert abs(abs(p-q)-difference)<1.e-12
            eps=difference*prob/(1+prob)
            h0=(prob*p+q)/(1+prob)
            assert abs(eps-abs(h0-q))<1.e-12 and abs(eps-prob*abs(h0-p))<1.e-12
            part.append([run,k,format(cut,'.17g'),prob,p,q,difference,.5*difference,eps,h0,
                         ((1+difference)/(1-difference))**2])
            diag.append([run,k,*weighted(f[k],w),*weighted(g[k],z),difference])
            if k in ('n','Xi0','gap'):print(k,np.round(diag[-1][2:],5))
    save('ns_coarse','pipeline parameter cut wide_mass conditional_cdf direct_cdf gap half min_change target min_ratio_span',part)
    save('ns_prior','pipeline posterior_mass logZ_diff implied_diff discrepancy naive_combined_error ESS_cond ESS_narrow',stats)
    save('ns_check','pipeline parameter old_lo old_med old_hi direct_lo direct_med direct_hi sup_cdf',diag)
    save('ns_detail','pipeline selection parameter lo med hi fraction_Xi above_001',details)
if __name__=='__main__':
    tags=[tag for tag in hashes5 if '--two'not in sys.argv or 'icarogw'in tag]
    if '--extract'in sys.argv:extract(tags)
    calc(list(map(label,tags)))
