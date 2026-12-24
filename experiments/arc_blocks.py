"""Independent finite tests: exact integer sign collisions; direct tensor states in fixed-energy blocks.
No approximation in Hilbert dimension. Eigensolvers and trigonometric entries use double precision."""
import json,math
from collections import defaultdict
from itertools import product
import numpy as np
from arc_spectrum import spectrum,multiset
from resonance import multiplicity

def blocks(lev,n):
    g=defaultdict(list)
    for j in product(range(len(lev)),repeat=n): g[sum(lev[i] for i in j)].append(j)
    return [np.asarray(x,dtype=int).T for x in g.values()]
def overlap(lev,a,n,eta,noise,cut=-1):
    m=len(lev)
    assert len(a)==m
    w=a*a
    inv=np.sign(a)
    pure=np.outer(abs(a),abs(a))
    base=np.outer(abs(a),abs(a))*eta+(1-eta)*(np.diag(w) if noise=='deph' else np.eye(m)/m)
    if cut>=0:
        assert noise=='depol'
        p=eta+(1-eta)/m
    b=blocks(lev,n)
    total=dist=sq=0.
    for g in b:
        z=np.ones((g.shape[1],g.shape[1]))
        parity=inv[g].prod(axis=0)
        flag=parity[:,None]*parity[None,:]
        if np.min(flag)>0 and cut<0:
            total+=np.prod(np.diag(base)[g],axis=0).sum()
            continue
        if cut==-1:
            for t in g:
                z*=base[t[:,None],t[None,:]]
        else:
            c=[z.copy()]
            for t in g:
                Q=pure[t[:,None],t[None,:]]
                pos=p*Q
                neg=(1-eta)/m*((t[:,None]==t[None,:])-Q)
                c=[(neg*c[k] if k<len(c) else 0)+(pos*c[k-1] if k else 0) for k in range(min(cut,len(c))+1)]
            z=sum(c)
        D=z*(1-flag)
        total+=np.trace(z)
        sq+=(D*D).sum()
        dist+=np.abs(np.linalg.eigvalsh(D)).sum()/2
    if cut==-1: assert abs(total-1)<2e-11
    return float(dist),float(total),float(sq*m**n)
def check_fourier(lev,a,n,eta,t):
    # Compare the Hilbert-Schmidt norm of the complete dephased tensor difference
    # after spectral truncation to the Fourier calculation on the biased cube.
    m=len(lev)
    d,prob,sq=overlap(lev,a,n,eta,'depol',t)
    alpha=1/m
    p=eta+(1-eta)/m
    f=np.zeros(n+1)
    check=0
    for x in product([0,1],repeat=n):
        r=sum(x)
        if r<=t:
            q=(p**r)*(1-p)**(n-r)
            check+=q
            z=[(i-alpha)/math.sqrt(alpha*(1-alpha)) for i in x]
            for j in range(n+1): f[j]+=q*math.prod(z[:j])
    assert abs(prob-check)<1e-12
    levels=np.array(lev)
    grid=np.arange(n*(max(lev)-min(lev))+1)
    waves=np.exp(2j*np.pi*np.outer(grid,levels)/len(grid))
    H=(np.abs(waves@(a*a))**2-alpha)/(1-alpha)
    J=(np.abs(waves@(a*abs(a)))**2-alpha)/(1-alpha)
    value=2*sum(math.comb(n,j)*(f[j]**2)*np.mean(H**j-J**j) for j in range(n+1))
    assert abs(value-sq)<1e-8*(1+sq) and 2*d<=math.sqrt(sq)+1e-10
    return abs(float(value)-sq)
def main():
    errors=[]
    out=[]
    counts=0
    setups=[([0,1,2],np.array([1.,1.,-1.])/np.sqrt(3),2,6),
            ([0,1,3],np.array([1.,1.,-1.])/np.sqrt(3),3,6),
            ([0,1,3,8],np.array([3.,2.,-2.,-4.])/np.sqrt(33),3,5),
            ([0,1,4],np.array([2.,3.,-2.])/np.sqrt(17),4,6)]
    for L,a,k,maxn in setups:
        for n in range(1,maxn+1):
            direct=multiset(n,L,a)['quantum']
            if n<k: assert direct==0
            if n==k:assert direct>0
            for eta in [0,.04,.25,.5,.9,1]:
                ds=[]
                for model in ['deph','depol']:
                    distance,_,_=overlap(L,a,n,eta,model)
                    cap=sum(math.comb(n,t)*eta**t*(1-eta)**(n-t) for t in range(k,n+1))
                    assert -1e-12<distance<=cap+1e-11
                    if n<=k:assert abs(distance-direct*eta**k)<1e-11
                    if eta==1:assert abs(distance-direct)<1e-11
                    counts+=1
                    ds.append(distance)
                if n==4 and eta==.5 or (n==k and eta==1):out.append(dict(lev=L,weights=list(map(float,a)),n=n,eta=eta,diagonal=ds[0],mixed=ds[1]))
            if n<=4:
                for t in range(n+1):
                    errors.append(check_fourier(L,a,n,.37,t))
    counter=[]
    for h,q,maxn in [(2,5,12),(2,7,6),(2,11,4),(2,13,4),(3,11,6),(3,17,4)]:
        L,a,_,_=spectrum(h,q)
        negative=[int(t) for t,c in zip(L,a) if c<0]
        values=[]
        for n in range(1,maxn+1):
            cross,den=multiplicity(h+1,n,L,negative,[1])
            item=multiset(n,L,a)
            assert len(cross)==item['common']
            values.append([n,len(cross),item['quantum']])
        counter.append(dict(h=h,q=q,levels=[int(z) for z in L],negative=negative,values=values))
    return dict(matrix_comparisons=counts,biased_cube_comparisons=len(errors),max_error=max(errors),samples=out,small=counter)
if __name__=='__main__':print(json.dumps(main(),indent=2))
