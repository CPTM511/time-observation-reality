"""Conditional inference for a complementary measurement on the 20 ions.
No access to the external marker is assumed. Reads ZZZ only."""
from histories import *
from scipy.io import loadmat
from scipy.special import xlogy
from scipy.optimize import brentq
from itertools import combinations
from math import log,log1p
import hashlib,json
src=root.parent/'b-ion-records'/'data'
def read():
    d=json.loads((src/'couplings.json').read_text())
    assert d['initial']==int('01'*10,2)
    k=(src/'settings.txt').read_text().splitlines().index('Z'*20)
    f=src/'data_20.mat'
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='59d9785422fdb383dc18c62884e9fc28b656f2c22d6692357a18465fc4b98aee'
    for t,a in zip(d['times'],loadmat(f)['data'][0],strict=True):
        assert a[k,0]==k
        u=a[k,1:].astype(int)^int(d['initial'])
        bits=u[:,None]>>(19-np.arange(20))&1
        yield t*1000,u,bits
def coarse(bits,method):
    # Exact uniform reference masses for the coarse labels.
    if method=='two':
        i=bits[:,::2].sum(1);j=bits[:,1::2].sum(1)
        a=np.array([comb(10,l)for l in range(11)])/1024
        return 11*i+j,np.outer(a,a).ravel()
    if method=='distance':
        return bits.sum(1),np.array([comb(20,l)for l in range(21)])/2**20
    if method=='weight':
        return (bits^np.tile([0,1],10)).sum(1),np.array([comb(20,l)for l in range(21)])/2**20
    if method=='match':return (bits.sum(1)!=0).astype(int),np.array([1.,2**20-1])/2**20
    raise ValueError(method)
def pairtag(bits,S,detail):
    h=len(S);s=bits[:,S].sum(1)
    if detail==0:
        return s,np.arange(h,-1,-1)
    if detail==1:
        j=bits.sum(1)-s
        f=21-h
        return f*s+j,np.arange(f*(h+1)).reshape(-1,f)[::-1].ravel()
    if detail==2:
        # Preserve every selected bit and the excitation number in the rest.
        a=np.ones(20,dtype=bool);a[list(S)]=False
        j=(bits[:,a]^np.tile([0,1],10)[a]).sum(1)
        f=21-h;w=bits[:,S]@(2**np.arange(h))
        return f*w+j,np.arange(f*(2**h)).reshape(-1,f)[::-1].ravel()
    raise ValueError(detail)
Bset=np.array([1.025,1.1,1.25,1.5,2.,3.,5.,9.,17.,35.])
methods=['match','weight','distance','two']
masks=[s for h in (1,2,20)for s in combinations(range(20),h)]
trials=8*2*len(Bset)*(len(methods)+(20+190)*3+1)
rate=log(trials/.025)
def endpoint(a,n,k):
    # Scalar KL upper endpoints. For bounded observations, a proportion
    # need not be an integer multiple of 1/n.
    x=np.array(a)
    lo=x.copy();up=np.ones_like(x)
    for it in range(50):
        p=(lo+up)/2
        D=xlogy(x,x)-xlogy(x,p)+xlogy(1-x,1-x)-xlogy(1-x,1-p)
        lo,up=np.where(D<k/n,p,lo),np.where(D<k/n,up,p)
    return np.minimum(1,up+1.e-11)
def upper(mean,a,b,n):
    m=np.clip((mean-a)/(b-a),0,1)
    return a+(b-a)*endpoint(m,n,rate)
def split_rows(bits):
    for target in ['all']+masks:
        whole=target=='all'
        size=20 if whole else len(target)
        for detail in (methods if whole else range(3 if size<20 else 1)):
            if whole:tag,y=coarse(bits,detail)
            else:tag,y=pairtag(bits,target,detail)
            m=len(y)
            H=np.stack([np.bincount(q,minlength=m)for q in np.split(tag,2)])
            for fold in range(2):
                u,v=H[fold],H[1-fold];n=int(v.sum())
                b=Bset
                if whole:
                    h=np.sqrt(u/y);h/=h@y
                    # Equivalent to a mixture with the uniform density.
                    A=1/(1/b[:,None]+(1-1/b[:,None])*h)
                    assert np.max(abs((1/A)@y-1))<5.e-13
                    a=A.min(axis=1)
                else:
                    h=np.sqrt((u[y]+.5)/(u+.5))
                    A=np.clip(h[None,:],1/b[:,None],b[:,None])
                    assert np.max(abs(A*A[:,y]-1))<1.e-12
                    a=1/b
                empirical=A@v/n
                limit=upper(empirical,a,b,n)
                def val(e):
                    h=limit+(b-a)*e
                    return np.minimum(1,h if whole else (1+h)/2)
                label='all' if whole else '-'.join(str(i)for i in target)
                yield label,str(detail),fold,n,empirical,a,b,limit,val(0),val(.01),val(.05)
def run_split():
    data=[];best=[];overview=[];probes=0
    for time,U,bits in read():
        n=len(U)
        groups={}
        for tag,detail,fold,h,z,a,b,L,t,t1,t5 in split_rows(bits):
            probes+=len(b)
            score=groups.setdefault(tag,[None]*3)
            for j,v in enumerate((t,t1,t5)):
                r=int(np.argmin(v))
                s=[time,tag,[0,.01,.05][j],detail,fold,h,z[r],a[r],b[r],L[r],v[r]]
                if score[j] is None or v[r]<score[j][-1]:score[j]=s
            if tag=='all':
                data.extend([time,tag,detail,fold,h,*s]for s in zip(z,a,b,L,t,t1,t5))
        best.extend(r for g in groups.values()for r in g)
        m=np.unique(U,return_counts=True)[1]
        naive=np.sqrt(m/n).sum()**2/2**20
        for j in range(3):
            ps=np.array([v[j][-1] for k,v in groups.items()if k!='all'])
            v=groups['all'][j]
            overview.append([time,v[2],n,len(m),naive,v[-1],*np.quantile(ps[:20],[0,.5,1]),
                             *np.quantile(ps[20:-1],[0,.5,1]),ps[-1]])
            if not j:print(time,np.round(overview[-1][4:],5),flush=True)
    assert probes==trials
    table('full_splits','ms target detail fold n empirical min max upper bound bound01 bound05',data)
    table('external','ms target error detail fold n empirical minimum maximum kl bound',best)
    table('summary','ms error n observed naive full one_min one_med one_max two_min two_med two_max parity',overview)
def prequential():
    # One-sided lower bound on the evidence for an overly high guessing rate.
    # b=upper envelope and c>b, E(x)=product (c-score)/(c-x).
    # Valid for increments chosen from the past, for each fixed b,c policy.
    shuffled=np.random.default_rng(641953)
    variants=[.0005,.01,.1]
    r=log(8*len(methods)*len(Bset)*len(variants)/.025)
    seq=[];overview=[]
    for time,x,bits in read():
        bits=bits[shuffled.permutation(len(bits))]
        s=[]
        for mode in methods:
            tags,y=coarse(bits,mode)
            counts=np.eye(len(y))[tags].cumsum(axis=0)-np.eye(len(y))[tags]
            mass=np.sqrt(counts/y)
            amp=mass@y
            a=mass[np.arange(len(tags)),tags]/np.where(amp>0,amp,1)
            a[0]=1.
            assert np.all(a>=0)
            for b in Bset:
                z=1/(1/b+(1-1/b)*a)
                for eta in variants:
                    c=b*(1+eta)
                    res=c-np.exp((np.sum(np.log(c-z))-r)/len(z))+2.e-11
                    assert res>0
                    s.append([time,mode,b,eta,len(tags),min(1,res),min(1,res+b*.01),min(1,res+b*.05)])
        seq+=s
        overview.append([time,*np.min(np.array([a[-3:]for a in s]),axis=0)])
        print('all',*overview[-1],flush=True)
    table('online','ms method cap reserve n bound bound01 bound05',seq)
    table('whole','ms bound bound01 bound05',overview)
if __name__=='__main__':prequential();run_split()
