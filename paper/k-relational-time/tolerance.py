"""Contrast witnesses tested against finite coverage, detuning and reference uncertainty."""
from history import *
from itertools import product

def check():
    rows=[];models=[];rg=np.random.default_rng(840062)
    n=len(S);d=n*n
    for name,C in clocks.items():
        top,rho,W,terms=kernel(name)
        E=(C[:,None]+S[None,:]).ravel()
        Wb=np.kron(np.ones((n,n)),W)
        ideal=twirl(Wb,E)
        asym=np.linalg.eigvalsh(ideal).min()
        assert asym>-1e-12
        for L in [5,6,8,17,18,23,33,34,35,36,50]:
            t=2*pi*(np.arange(L)-.5*(L-1))/L
            def V(vals):
                # Pointer amplitude for each grid point and every system output, scaled by 1/sqrt(L)
                return (np.tile(np.eye(n),(L,n))*np.repeat(np.exp(1j*np.outer(t,vals)),n,axis=0))/np.sqrt(L)
            v0=V(E)
            err=np.linalg.norm(v0.conj().T@v0-np.eye(d),2)
            full=Wb*np.mean(np.exp(1j*(E[:,None]-E[None,:])*t[:,None,None]),axis=0)
            inv=np.linalg.norm(full-ideal,2)
            if L>=35:assert max(err,inv)<1e-12
            models.append([name,L,err,inv,np.linalg.eigvalsh(full).min()])
            if L!=35:continue
            for i in range(13):
                z=rg.uniform(-1.,1.,size=d)
                z=(z-z.min())/(z.max()-z.min())*2-1
                for delta in (.0001,.001,.01,.02,.05):
                    v=V(E+delta*z)
                    err1=np.linalg.norm(v-v0,2)
                    u=v.conj().T@np.kron(np.eye(L),W)@v
                    md=np.linalg.norm(u-ideal,2)
                    md0=np.linalg.eigvalsh(u).min()
                    est1=np.expm1(pi*delta)
                    est2=np.expm1(2*pi*delta)*np.linalg.norm(W,2)
                    assert err1<=est1+1e-12 and md<=est2+1e-12
                    rows.append([name,i,delta,err1,est1,md,est2,md0])
        print(name,top,'margin/v',W.trace()/n/top/np.linalg.norm(W,2))
    write("grid",'name settings isometry_error norm_error min_weight',models)
    write("detune",'name sample delta map_error map_bound witness_error witness_bound min_data',rows)

def products():
    cols=[]
    for d in range(2,9):
        # Two symmetric systems using copies. Show multiplicative obstruction for
        # independent or correlated clock states, with fixed non-degenerate total labels.
        S0=2**np.arange(d)-1
        for i,C in enumerate([S0, S0[-1]-S0]):
            one=shells(C,S0)
            v=max(map(len,one.values()))
            assert v==[2,d][i]
            for k in [1,2,3]:
                width=2*int(S0[-1])+1
                freq=np.array([sum(width**r*x for r,x in enumerate(y))for y in product(S0,repeat=k)])
                clock=int(freq.max())-freq if i else freq
                dist=Counter((freq[:,None]+clock[None,:]).ravel())
                m=max(dist.values())
                assert m==v**k
                cols.append([d,i,k,len(freq),freq.max(),m,m/len(freq)])
    write('dilation','base reflected copies dimension max_frequency max_shell F_max',cols)

if __name__=='__main__':check();products()
