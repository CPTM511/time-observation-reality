"""Predict the observed triplet tables using an archived theoretical state.
Never reconstruct a state from these outcomes. Respect the sign of every basis.
"""
from conditional import *
from scipy.special import logsumexp
from scipy.stats import binom
from itertools import product
from functools import lru_cache

EPS=(0.,.01,.02,.05)
cells=[f'c{i:03b}'for i in range(8)]


@lru_cache(None)
def unitary(s):
    h=np.sqrt(.5)
    r=np.ones((1,1),complex)
    for c in s:
        b={'Z':np.eye(2),'X':h*np.array([[1,1],[-1,1]]),
           'Y':h*np.array([[1,-1j],[-1j,1]]),'y':h*np.array([[1,1j],[1j,1]])}[c]
        r=np.kron(r,b)
    verify(np.allclose(r@r.conj().T,np.eye(8)),'rotation')
    return r


@lru_cache(None)
def noisy(p):
    a=np.array([[1-p,p],[p,1-p]])
    return np.kron(np.kron(a,a),a)


def prediction(mat,s):
    u=unitary(s)
    diag=np.diag(u@mat@u.conj().T)
    verify(np.abs(diag.imag).max()<1.e-10 and diag.real.min()>-1.e-10,'probabilities')
    p=np.maximum(0.,diag.real)
    verify(abs(p.sum()-1)<1.e-9,'sum')
    return p/p.sum()


def exact_tilt(cnt,probs):
    # Re-form log weights to allow a tilted alternative even for very small tails.
    if np.min(probs)<=0:return None,None,None,None
    y=np.dot(np.log(probs),P)
    z=min(cnt[P>0])
    t=np.arange(-z,min(cnt[P<0])+1)
    a=-LFACT[cnt[None,:]+t[:,None]*P].sum(axis=1)
    b=a+t*y
    p=min(1.,2*np.exp(min(logsumexp(b[:z+1]),logsumexp(b[z:]))-logsumexp(b)))
    gain=logsumexp(a)-logsumexp(b)
    d=t@np.exp(b-logsumexp(b))
    return float(y),float(p),float(gain),float(d)


def compare(path,src,save=True):
    path=Path(path)
    tests=list(csv.DictReader((path/'triplets.csv').open()))
    states=np.load(Path(src)/'ideal_marginals.npy',allow_pickle=False)
    verify(states.shape==(8,18,8,8) and np.min(np.linalg.eigvalsh(states))>-1e-10,'triplets')
    byrate={p:[]for p in EPS}
    for r in tests:
        t,b,j,n=[int(r[k])for k in ['time_index','row','first_bit','shots']]
        a=prediction(states[t,j],r['setting'])
        cnt=np.array([int(r[k])for k in cells])
        for p in EPS:
            q=noisy(p)@a
            y,res,gain,d=exact_tilt(cnt,q)
            r0=float(r['displacement'])
            out=dict(time=t,row=b,start=j,basis=r['setting'],error_rate=p,shots=n,
                    primary=int(float(r['p_bonf'])<=level),null_shift=r0,ideal_shift=d,
                    min_expected=q.min()*n,unsupported=int(cnt[q==0].sum()),
                    tv=np.abs(cnt/n-q).sum()/2,theta=y,residual_p=res,log_gain=gain,
                    **{f'q{i:03b}':v for i,v in enumerate(q)})
            byrate[p].append(out)
    for p,rows in byrate.items():
        probs=np.array([[r[f'q{i:03b}']for i in range(8)]for r in rows])
        cnt=np.array([[int(r[k])for k in cells]for r in tests])
        n=cnt.sum(axis=1)[:,None]
        tails=np.minimum(1.,2*np.minimum(binom.cdf(cnt,n,probs),binom.sf(cnt-1,n,probs)))
        verify(np.isfinite(tails).all(),'tails')
        for o,u in zip(rows,tails.min(axis=1)):o['cell_p_min']=float(u)
        report(p,rows)
    if save:write(path/'forecast.csv',[v for lst in byrate.values()for v in lst])
    return byrate


def report(p,rows):
    supported=[r for r in rows if r['theta']is not None]
    afterzero=[r for r in rows if r['time']>0]
    main=[r for r in supported if r['primary']]
    strongest=next(r for r in rows if (r['time'],r['row'],r['start'])==(7,10,0))
    def frac(group):
        return (sum(r['theta']*r['null_shift']>0 for r in group),len(group))
    print('p',p,'unsupported_tables',sum(r['unsupported']>0 for r in rows),
        'conditional_n',len(supported),'signs',frac(main),
        'failures conditional',sum(r['residual_p']<=level/M for r in supported),
        'failures_any_cell',sum(r['cell_p_min']<=level/(8*M)for r in rows),
        'after_zero',sum(r['cell_p_min']<=level/(8*M)for r in afterzero),
        'median tv',round(np.median([r['tv']for r in afterzero]),6),
        'gain',round(sum(r['log_gain']for r in afterzero),3),
        'first_gain',round(sum(r['log_gain'] for r in afterzero if r['start']==0),3))
    print('example',*(float(strongest[k])for k in ('theta','residual_p','tv','cell_p_min')))
    print('predicted',np.round([strongest[f'q{i:03b}']for i in range(8)],4))


if __name__=='__main__':
    data,out=sys.argv[1:] or ('data','reproduction')
    compare(out,data)
