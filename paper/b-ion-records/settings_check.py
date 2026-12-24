"""Compatibility of redundant measurement settings, as a diagnostic.
Uses only observed words at the same nominal time. Do not pool without checking.
"""
from conditional import *
from collections import Counter,defaultdict


def one_variant(data,labels,signed):
    ans=[]
    for t,rows in enumerate(data):
        n=rows.shape[1]
        bit=((rows[:,:,None]>>np.arange(19,-1,-1))&1).astype(np.int8)
        if signed:
            sign=np.array([[letter.islower()for letter in lab]for lab in labels])
            bit^=sign[:,None,:]
        for dist in (0,1,2):
            for i in range(20-dist):
                g=defaultdict(list)
                for b,lab in enumerate(labels):
                    k=lab[i].upper()+(lab[i+dist].upper()if dist else '')
                    g[k].append(b)
                verify(len(g)==(9 if dist else 3),'directions')
                for k,group in g.items():
                    a=bit[group,:,i].copy()
                    if dist:a=2*a+bit[group,:,i+dist]
                    for cell in (range(4)if dist else [1]):
                        counts=(a==cell).sum(axis=1)
                        for pos,b in enumerate(group):
                            ans.append((t,b,i,dist,k,cell,n,len(group)*n,int(counts[pos]),int(counts.sum())))
    M=len(ans)
    verify(M==36288,'family')
    n,N,x,s=np.array([r[-4:]for r in ans]).T
    tails=np.minimum(1.,2*np.minimum(hypergeom.cdf(x,N,s,n),hypergeom.sf(x-1,N,s,n)))
    verify(np.isfinite(tails).all(),'finite')
    return [dict(time=t,row=b,start=i,dist=dist,pair=axis,cell=cell,n=n,N=N,x=x,s=s,
                 diff=x/n-(s-x)/(N-n),p=p,p_bonf=min(1.,p*M))
            for (t,b,i,dist,axis,cell,n,N,x,s),p in zip(ans,tails)]


def run(folder,out):
    data,labels=load(folder)
    for signed in (True,False):
        results=one_variant(data,labels,signed)
        if signed:write(Path(out)/'overlap.csv',results)
        hits=[r for r in results if r['p_bonf']<=level]
        print('basis sign correction',signed, 'incompatible',len(hits),'of',len(results),
              'distances',dict(Counter(r['dist']for r in hits)),
              'times',dict(Counter(r['time']for r in hits)))
        print('smallest',min(results,key=lambda r:r['p']))


if __name__=='__main__':run(*(sys.argv[1:]or ('data','reproduction')))
