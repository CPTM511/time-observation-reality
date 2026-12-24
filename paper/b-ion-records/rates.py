"""Instantaneous rate bounds from single-time records of a spin network.
No interpolation of the eight time snapshots. All rates have units per second.
"""
from conditional import *
from dynamics import indices,initial,evolution,only_three
from fractions import Fraction as Q
from scipy.special import logsumexp
from decimal import Decimal
import json

sites=np.arange(20)
signs=(-1)**sites
grid=10**9


def structure(source):
    h=json.loads((Path(source)/'couplings.json').read_text())
    # MSB labels for observations, LSB labels for the archived Hamiltonian matrix.
    jj=np.array(h['J'])[::-1,::-1]
    verify(np.max(abs(jj-jj.T))<1.e-12 and np.min(jj)>=0,'symmetric exchanges')
    weights=4*signs[:,None]*jj/20.
    settings=(Path(source)/'settings.txt').read_text().splitlines()
    matrices={}
    for i,s in enumerate(settings):
        valid=np.outer([c in 'Yy' for c in s],[c=='X'for c in s])
        if np.any(valid):matrices[i]=valid*weights/3
    missing=(sites[:,None]-sites[None,:])%3==0
    verify(len(matrices)==12 and np.max(abs(sum(matrices.values())-weights*(~missing)))<1e-11,'coverage')
    return h,weights,matrices,missing


def hidden_upper(source):
    # Rotate sign-adjusted YX+XY to XX-YY. In the Z basis all entries
    # are nonnegative pair flips of equal bits. Componentwise majorization
    # followed by an exact positive-vector bound certifies the norm upper bound.
    j=json.loads((Path(source)/'couplings.json').read_text(),parse_float=Decimal)['J']
    total=Q(0);pairs=[]
    for r in range(3):
        g=list(range(r,20,3));d=1<<len(g)
        nbr=[[]for s in range(d)]
        for a,i in enumerate(g):
            for b,l in enumerate(g[:a]):
                k=max(j[19-i][19-l],j[19-l][19-i])
                weight=math.ceil(abs(Q(k))*8*grid/20)
                for s in range(d):
                    if ((s>>a)^(s>>b))&1==0:
                        nbr[s].append((s^(1<<a)^(1<<b),weight))
        def apply(v):return [sum(w*v[k]for k,w in row)for row in nbr]
        # Strict positive iterates avoid zero denominators; the added shift
        # is removed when taking the final ratios.
        v=[1]*d
        for i in range(90):v=[v0*(20*grid)+x for v0,x in zip(v,apply(v))]
        w=apply(v)
        upper=max(Q(x,y*grid)for x,y in zip(w,v))
        ray=Q(sum(x*y for x,y in zip(w,v)),sum(y*y for y in v)*grid)
        lower=ray-len(g)*(len(g)-1)*Q(1,2*grid)
        pairs.append((float(lower),float(upper)))
        total+=upper
    bound=math.ceil(total*10**5)/1e5
    print('hidden blocks',pairs,'certified upper sum',bound)
    return bound


def expectation_pairs(psi):
    # psi has dimension 2^19, representing the even sector by its lower 19 bits.
    q=np.zeros((20,20))
    for i in sites:
        for j in range(i+1,20):
            x=(indices^((1<<(19-i))|(1<<(19-j))))&(2**19-1)
            tmp=(1j*psi*psi[x].conj()).real
            q[i,j]=np.sum(tmp*(1-2*((indices>>(19-i))&1)))
            q[j,i]=np.sum(tmp*(1-2*((indices>>(19-j))&1)))
    return q


def build_reference(source,exe,folder):
    h,*_=structure(source)
    seq,m,rem=evolution(exe,h,h['times'][1:])
    zero=np.zeros(len(indices),dtype=complex)
    zero[initial]=1
    a=np.stack([expectation_pairs(psi)for psi in [zero,*seq]])
    np.save(Path(folder)/'reference_yx.npy',a,allow_pickle=False)
    # The simulation may also be checked against the archived local matrices.
    matrices=np.load(Path(source)/'ideal_marginals.npy',allow_pickle=False)
    worst=0.
    for i,state in enumerate([zero,*seq]):
        full=np.zeros(2**20,dtype=complex)
        full[indices]=state
        worst=max(worst,np.max(abs(only_three(full)-matrices[i])))
    print('recomputed reduced density matrices, absolute error',worst)
    verify(worst<1.e-9,'state replay')
    return a


def bet_upper(v,alpha):
    # E[(1-lam)+lam*(1-X)/(1-m)] <= 1 for E[X|past] >= m, X in [-1,1].
    # A fixed (pre-data) test at the true mean gives marginal coverage
    # even if candidate values of m are inspected for inversion.
    lams=(np.arange(1.,20.)/20.)[:,None]
    diff=lams*(1-v)[None,:]
    def logev(m):
        return logsumexp(np.log((1-lams)+diff/(1-m)).sum(axis=1))-np.log(len(lams))+np.log(alpha)
    if logev(1-1.e-12)<0:return 1.
    out=brentq(logev,-1,1-1.e-12,xtol=1e-13)
    return min(1.,out+2e-11)


def run(source,folder,exe=None):
    folder=Path(folder);folder.mkdir(exist_ok=True,parents=True)
    data,labels=load(source)
    h,w,mats,hidden=structure(source)
    full_norm=np.abs(w).sum()
    limit=hidden_upper(source)
    amps={b:np.abs(v).sum()for b,v in mats.items()}
    L=sum(amps.values())
    print('observed range',L,'total row-sum bound',full_norm)
    model=build_reference(source,exe,folder)if exe else np.load(folder/'reference_yx.npy',allow_pickle=False)
    rows=[];totals=[]
    for t,raw in enumerate(data):
        n=raw.shape[1];x=0.;lo=0.;hi=0.
        al=1/float(2*8*len(mats)*100)
        lower=0.;upper=1.;max_off=0.
        for b,terms in mats.items():
            s=labels[b]
            bit=(raw[b,:,None]>>(19-sites))&1
            values=(1.-2*bit)*np.array([1-2*y.islower()for y in s])
            y=np.sum(values*(values@terms),axis=1)
            amp=amps[b]
            verify(np.max(np.abs(y))<=amp+1.e-10,'score range')
            mu=float(y.mean())
            l=-bet_upper(-y/amp,al)*amp;u=bet_upper(y/amp,al)*amp
            x+=mu;lo+=l;hi+=u
            target=float(np.sum(terms*model[t]))
            max_off=max(max_off,max(0,l-target,target-u)/(2*amp))
            if abs(target)>1e-10:
                lower=max(lower,min(l/target,u/target))
                upper=min(upper,max(l/target,u/target))
            else:verify(l<=0<=u,'zero-expectation example')
            rows.append(dict(time=t,row=b,pattern=s[:3],n=n,scale=amp,mean=mu,
                             bet_low=l,bet_high=u,simulated=target,std=y.std()))
        independent=np.sqrt(2*sum(v*v for v in amps.values())*np.log(2*8/level)/n)
        safe=L*np.sqrt(2*np.log(1/al)/n)
        realz=(1.-2*((raw[0,:,None]>>(19-sites))&1))@signs/20
        total=dict(time=t,ms=t/2,n=n,magnetization=realz.mean(),observed=x,
              simulated_observed=float(np.sum(w*model[t]*(~hidden))),
              simulated_missing=float(np.sum(w*model[t]*hidden)),
              simulated_total=float(np.sum(w*model[t])),
              worst_missing=limit,bet_observable_low=lo,bet_observable_high=hi,
              low=lo-limit,high=hi+limit,slack=max(0.,-hi-limit,lo-limit),
              score_error_threshold=max(0.,-hi-limit,lo-limit)/(2*L),
              stationary_trace_distance=max(0.,-hi-limit,lo-limit)/(2*L),
              mixed_state_lower=lower,mixed_state_upper=upper,reference_tv_gap=max_off,
              row_hoeffding_low=x-safe-limit,row_hoeffding_high=x+safe+limit,
              independent_low=x-independent-limit,independent_high=x+independent+limit)
        totals.append(total)
        print(t,'estimates',*(round(total[k],4)for k in ('observed','low','high','score_error_threshold',
              'row_hoeffding_high','independent_high','mixed_state_lower','mixed_state_upper','reference_tv_gap')))
    write(folder/'scores.csv',rows);write(folder/'rates.csv',totals)


if __name__=='__main__':run(*sys.argv[1:])
