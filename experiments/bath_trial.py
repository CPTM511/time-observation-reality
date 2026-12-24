"""Ancillary discrete projection diagnostic, ternary score tests and explicit comparison equilibria."""
from bath_design import *
from bath_rotor_cert import PAR
from bath_data import put
from scipy.optimize import minimize_scalar
def competitors():
    q,_=model()
    p=.6555;n=.2363
    pi,P=transition(p,n**(1-p),n)
    return q,pi[:,None,None]*P[:,:,None]*P[None,:,:]
def checkhold():
    import json
    a=json.load(open('bath_analysis.json'))
    def compress(t):
        Q=np.array(t['counts']).reshape(4,4,4)
        E=np.eye(3)[[0,1,1,2]]
        u=np.einsum('ijk,il,jm,kn->lmn',Q,E,E,E)/Q.sum()
        vals=moment(u)
        assert min(vals)>0
        bnd=bound(*vals)
        op=minimize_scalar(lambda h:-bound(*vals,h),bounds=(0,1),method='bounded')
        ts=[]
        for e,par,N in PAR:
            pars=list(map(float,par.split()))
            o=ext(u,pars,float(e))
            ts.append(float(o['mean']))
        return dict(mom=vals,half=bnd,worst=[op.x,-op.fun],scores=ts,counts=np.rint(u*Q.sum()).astype(int))
    return [dict(lag=v['lag'],training=compress(d['train']),test=compress(d['test']),each=[compress(t)for t in d['each']])for v in a['primary']for d in [v['directions']['quartiles']]]
def simulate(rng,q,R,N,ntr=20000):
    m=rng.multinomial(N,q.ravel(),size=ntr)@np.log(R.ravel())
    return dict(trials=ntr,above20=int((m>=np.log(20)).sum()),percentiles=np.quantile(m,[.05,.5,.95]))
def perturb(q,H,d,target):
    j=np.argmax(H)if target else np.argmin(H)
    k=np.argmin(H)if target else np.argmax(H)
    r=q.copy().ravel()
    for l in np.argsort(H.ravel())[::-1 if not target else 1]:
        t=min(d,r[l]);r[j]+=t;r[l]-=t;d-=t
        if d<1e-14:break
    return r.reshape(q.shape)
def sim():
    q,s=competitors()
    ans=[]
    rng=np.random.default_rng(23122026)
    for eps,par,N in PAR:
        d=float(eps);r=ext(q,list(map(float,par.split())),d)
        R=r['R']
        n0=perturb(s,R,d,True);a1=perturb(q,R,d,False)
        null=simulate(rng,n0,R,N);alt=simulate(rng,a1,R,N)
        assert np.sum(n0*R)<=1
        ans.append(dict(d=d,N=N,measr=r,controls=null,artificial=alt,delta_vs_obs=np.max(abs(q-s))))
    return ans
def probe():
    p=[]
    for N in [4,8,12,16,24,32,64]:
        for rho in [.001,.01,.02,.05,.10,.20,.50]:
            q,e=model(N=N,rho=rho)
            p.append(dict(params=[N,rho],rate=e,**metrics(q)))
    return p
if __name__=='__main__':put(dict(hold=checkhold(),sim=sim(),probe=probe()))
