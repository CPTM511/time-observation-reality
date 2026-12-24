"""Clocks with identical return probabilities; direct joint states and analytical dual witnesses."""
import numpy as np
from itertools import combinations
from collections import Counter,defaultdict
from math import sqrt,pi
from atomic import write

S=np.array([0,1,4,10,12,17])  # Bloom's collision-free example
T=np.array([0,1,8,11,13,17])
clocks={'matched':17-S,'same':S,'other_minus':17-T,'other_plus':T}

def shells(C,E):
    dd=defaultdict(list)
    for i in range(len(C)):
        for j in range(len(E)):dd[int(C[i]+E[j])].append((i,j))
    return dd

def twirl(rho,energies):
    return rho*(energies[:,None]==energies[None,:])
def condition(rho,C,t):
    w=np.exp(-1j*t*np.asarray(C))
    d=rho.shape[0]//len(C)
    return np.einsum('i,iajb,j->ab',w.conj(),rho.reshape(len(C),d,len(C),d),w)

def kernel(name):
    C=clocks[name]
    z=(sqrt(5)-1)/2
    top=1./{'matched':1.,'same':5.,'other_minus':3.,'other_plus':3+z}[name]
    groups=shells(C,S)
    n=len(C);d=len(S);w=np.ones(d)
    if name=='other_plus':
        w=np.where(np.isin(S,[0,10,12]),1.,z)
    W=np.diag(w*w)
    rho=np.zeros((n*d,n*d))
    data=[]
    coverage=set()
    for e,pairs in sorted(groups.items()):
        ix=[i*d+j for i,j in pairs]
        J=[j for i,j in pairs]
        m=len(J);block=np.zeros((m,m))
        if m>=2:
            # Primal positive blocks; all off-diagonal entries equal 1 before scaling.
            block=np.ones((m,m))
            if m==2:
                block[0,0]=w[J[1]]/w[J[0]];block[1,1]=1/block[0,0]
            for j,k in combinations(J,2):
                assert tuple(sorted([j,k]))not in coverage
                coverage.add(tuple(sorted([j,k])))
                if m==2:f=-w[j]*w[k]
                elif m==3:
                    l=next(v for v in J if v not in [j,k])
                    f=(w[l]**2-w[j]**2-w[k]**2)/2.
                else:f=-1./(m-1)
                W[j,k]=W[k,j]=f
        rho[np.ix_(ix,ix)]=block*top/d
        data.append([name,e,m,'_'.join(str(S[j])for j in J),'_'.join(str(i)for i,j in pairs),
                     np.min(np.linalg.eigvalsh(block)),np.min(np.linalg.eigvalsh(W[np.ix_(J,J)])),
                     block.trace()*top/d])
    assert len(coverage)==d*(d-1)//2
    assert min(r[5]for r in data)>-1e-12 and min(r[6]for r in data)>-1e-12
    assert np.min(np.linalg.eigvalsh(rho))>-1e-12 and abs(np.trace(rho)-1)<1e-12
    assert abs(W.sum()/W.trace()-1+1/top)<1e-12
    return top,rho,W,data

def run():
    comp=[];states=[];observables=[];groups=[];results=[]
    d=len(S);ts=np.linspace(0.,2*pi,121)
    gaps=lambda A:Counter([abs(int(i-j))for i,j in combinations(A,2)])
    assert max(gaps(S).values())==1
    baseline=abs(np.exp(1j*ts[:,None]*S[None,:]).mean(1))**2
    for name,C in clocks.items():
        assert gaps(C)==gaps(S)
        top,rho,W,gi=kernel(name)
        groups.extend(gi)
        energy=(C[:,None]+S[None,:]).ravel()
        assert abs(twirl(rho,energy)-rho).max()<1e-12
        sep=twirl(np.ones_like(rho)/rho.shape[0],energy)
        full=lambda v:(1-v)*np.eye(d)/d+v*np.ones((d,d))/d
        assert abs(condition(sep,C,0.)-full(1/d)).max()<1.e-12
        for t,ref in zip(ts,baseline):
            q=condition(rho,C,t)
            pt=abs(np.exp(1j*t*C).mean())**2
            rot=np.exp(-1j*t*S)
            q0=full(top)*rot[:,None]*rot.conj()[None,:]
            qsep=condition(sep,C,t)
            q1=full(1/d)*rot[:,None]*rot.conj()[None,:]
            err0=np.max(abs(q-q0));err1=np.max(abs(qsep-q1))
            assert abs(pt-ref)<1e-12 and max(err0,err1)<1.e-12
            results.append([name,t,pt,ref,abs(pt-ref),err0,err1])
        for i,j in zip(*np.nonzero(rho)):states.append([name,i//d,i%d,j//d,j%d,rho[i,j]])
        for i in range(d):
            for j in range(d):observables.append([name,i,j,W[i,j]])
        maxsize=max(r[2] for r in gi)
        noise=(top-1./d)/top
        point=np.sum(W*full(top));fail=np.sum(W*full(top+.01))
        assert abs(point)<1.e-12 and fail<0.
        comp.append([name,top,maxsize,maxsize/d,1./d,noise,point,fail,np.linalg.norm(W,2)])
        print(name,top,maxsize,point)
    write('clock_summary','name v_max max_shell F_max separable_v white_noise_to_sep tr_at_max beyond_plane norm_W',comp)
    write('clock_states','name c1 s1 c2 s2 entry',states)
    write('clock_witness','name i j entry',observables)
    write('energy_shells','name total dim system_energies clock_labels min_primal min_dual probability',groups)
    write('histories','name t return baseline return_error history_error sep_error',results)
    print('worst',np.max(np.array([r[-3:]for r in results]),0))

if __name__=='__main__':run()
