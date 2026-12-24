"""Matched exact conditional tests for binary triplets in the Kurmapu archive.
All times and settings are distinct. Within a setting, no other basis is used.
Usage: python conditional.py data output_directory
"""
from pathlib import Path
import numpy as np
from scipy.io import loadmat
from scipy.special import gammaln
from scipy.optimize import brentq
from scipy.stats import hypergeom
import csv,hashlib,math,sys

P=np.array([1,-1,-1,1,-1,1,1,-1],dtype=np.int64)
M=8*27*18
level=.01
LFACT=gammaln(np.arange(1302)+1)
SIZES=[1300,1000,1000,900,1000,1000,700,1000]


def verify(cond,message):
    if not cond:raise ValueError(message)


def load(folder):
    p=Path(folder)
    file=p/'data_20.mat'
    verify(hashlib.sha256(file.read_bytes()).hexdigest()=='59d9785422fdb383dc18c62884e9fc28b656f2c22d6692357a18465fc4b98aee','source mismatch')
    data=loadmat(file)['data'][0]
    labels=(p/'settings.txt').read_text().splitlines()
    verify(len(labels)==27 and len(data)==8,'settings')
    rows=[]
    for t,a in enumerate(data):
        verify(a.shape==(27,1+SIZES[t]) and np.array_equal(a[:,0],np.arange(27)),'row labels')
        verify(a[:,1:].min()>=0 and a[:,1:].max()<2**20,'range')
        rows.append(a[:,1:].copy())
    return rows,labels


def write(path,rows):
    with Path(path).open('w',newline='',encoding='utf-8')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)


def fiber(counts):
    # Adding t to all even cells and subtracting t from all odd cells leaves
    # every two-way margin fixed. No other direction preserves all of them.
    counts=np.asarray(counts,dtype=np.int64)
    zero=min(counts[P>0])
    ts=np.arange(-zero,min(counts[P<0])+1)[:,None]
    lwt=-LFACT[counts[None,:]+ts*P].sum(axis=1)
    w=np.exp(lwt-lwt.max())
    return int(zero),w/w.sum()


def stratified(cells,block):
    z=0;w=np.ones(1)
    for k in range(0,len(cells),block):
        a,p=fiber(np.bincount(cells[k:k+block],minlength=8))
        z+=a;w=np.convolve(w,p)
    return z,w/w.sum()


def central(z,w):
    return min(1.,2*min(w[:z+1].sum(),w[z:].sum()))


def summary(z,w):
    return (float(central(z,w)),float(z-np.dot(np.arange(len(w)),w)),len(w))


def bounds(z,w,alpha):
    # Invert both inclusive tails in the exponential family. Infinite endpoints
    # occur at the edges and remain infinite in the recorded results.
    positions=np.arange(len(w))-z
    with np.errstate(divide='ignore'):base=np.log(w)
    def calc(lam,positive):
        a=base+lam*positions
        v=np.exp(a-a.max())
        return (v[z:]if positive else v[:z+1]).sum()/v.sum()-alpha/2
    lo=-math.inf if z==0 else brentq(calc,-200,200,args=(True,))
    hi=math.inf if z==len(w)-1 else brentq(calc,-200,200,args=(False,))
    return lo,hi


def test_row(cells,t,b,j,labels,drift):
    n=len(cells)
    cnt=np.bincount(cells,minlength=8)
    z,w=fiber(cnt)
    p,delta,width=summary(z,w)
    halves=[cells[:n//2],cells[n//2:],cells[::2],cells[1::2]]
    f={};s={}
    for name,h in zip(('first','second','alternatingA','alternatingB'),halves):
        val,d,_=summary(*fiber(np.bincount(h,minlength=8)))
        f['p_'+name]=val;s['direction_'+name]=int(np.sign(d))if abs(d)>1e-10 else 0
    zb,wb=stratified(cells,100)
    pb,db,nb=summary(zb,wb)
    lo,hi=bounds(z,w,level/M)
    for v,h in enumerate(np.bincount(halves[0],minlength=8)):
        drift.append((t,b,j,'triplet',v,n,int(cnt[v]),int(h)))
    obs=np.dot(np.log(cnt),P)if cnt.min()>0 else ''
    return dict(time_index=t,row=b,first_bit=j,setting=labels[b][j:j+3],shots=n,
                **{f'c{i:03b}':int(x)for i,x in enumerate(cnt)},null_tables=width,
                displacement=delta,log_odds_raw=obs,p=p,p_bonf=min(1,p*M),
                log_odds_lo=lo,log_odds_hi=hi,k_lo=-hi/8,k_hi=-lo/8,
                p_holm=0.,block_p=pb,block_displacement=db,block_support=nb,
                block_bonf=min(1,pb*M),**f,**s)


def drift_checks(dr,path):
    v=np.array([r[-3:]for r in dr],dtype=np.int64)
    n,x,y=v.T
    p=np.minimum(1,2*np.minimum(hypergeom.cdf(y,n,x,n//2),hypergeom.sf(y-1,n,x,n//2)))
    verify(len(p)==216*(20+18*8) and np.isfinite(p).all(),'drift dimension')
    out=[dict(time=t,row=b,start=j,kind=k,cell=i,shots=a,total=c,first=d,
              diff=2.*(2*d-c)/a,p=float(u),p_bonf=min(1.,len(p)*u))
         for (t,b,j,k,i,a,c,d),u in zip(dr,p)]
    write(path/'order_checks.csv',out)
    print('order',len(p),'significant',sum(p<=level/len(p)),'smallest',min(p))
    return {k:sorted({(r['time'],r['row'])for r in out if r['kind']==k and r['p_bonf']<=level}) for k in ['bit','triplet']}


def run(folder,out):
    path=Path(out);path.mkdir(exist_ok=True,parents=True)
    data,labels=load(folder)
    tests=[];dr=[]
    for t,a in enumerate(data):
        for b,words in enumerate(a):
            n=len(words)
            for j in range(20):
                x=(words>>(19-j))&1
                dr.append((t,b,j,'bit',1,n,int(x.sum()),int(x[:n//2].sum())))
            for j in range(18):
                cells=(words>>(17-j))&7
                tests.append(test_row(cells,t,b,j,labels,dr))
    verify(len(tests)==M,'test count')
    holm=0.
    ordered=sorted(tests,key=lambda r:r['p'])
    for k,r in enumerate(ordered):
        holm=min(1.,max(holm,(M-k)*r['p']))
        r['p_holm']=holm
    write(path/'triplets.csv',tests)
    flagged=drift_checks(dr,path)
    print('settings flagged by drift', {k:len(a)for k,a in flagged.items()})
    print('total',len(tests),'degenerate',sum(r['null_tables']==1 for r in tests))
    for key in ('p_bonf','p_holm','block_bonf'):
        print(key,sum(row[key]<=level for row in tests))
    print('both',sum(r['p_bonf']<=level and r['block_bonf']<=level for r in tests))
    print('minimum',ordered[0])
    print('minimum block',min(tests,key=lambda r:r['block_p']))
    return tests


if __name__=='__main__':run(*(sys.argv[1:]or ('data','reproduction')))
