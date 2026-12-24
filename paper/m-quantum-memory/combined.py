"""Secondary checks, six-family adjustment. None was preregistered."""
from latent import *
from scipy.special import logsumexp
def checks():
    x=list(csv.DictReader((out/'latent_test.csv').open()))
    assert len(x)==300
    v=[]
    for t in names:
        z=[float(r['logE_lower'])for r in x if r['time']==t]
        assert len(z)==30
        v.append(logsumexp(z)-np.log(30))
    cutoff=log(45*6/.05)
    rows=[[names[i],names[j],v[i],v[j],v[i]+v[j],cutoff,v[i]+v[j]>cutoff]for i,j in combinations(range(10),2)]
    print('reject pairs',[(names.index(r[0]),names.index(r[1]),round(r[-3],3))for r in rows if r[-1]])
    write('pairs','first second log_first log_second log_pair threshold reject6',rows)
    # Readout numbers treated as fixed and exact, not as noisy estimates.
    a=[];b=[];c=[]
    for k,tag in enumerate(names):
        n=int(18*N[k])
        t=raw[k].reshape(18,18,2,2)[:,:,0].sum(axis=(1,2))/n
        l,h=(.086,.964)if not k else (.027,.976)
        s=np.array([bern(p,n,log(180*2*6/.05))for p in t])
        for i,p in enumerate(t):
            a.append([tag,i,p,*s[i],l,h,s[i,0]>h,s[i,1]<l])
        b.append([tag,min(t),max(t),min(s[:,1]),max(s[:,0]),l,h,max(s[:,0])-h,l-min(s[:,1])])
        f=[r for r in csv.DictReader((out/'early.csv').open())if r['time']==tag]
        r=sqrt(log(2*27540*12/.05)/N[k])
        c.append([tag,r,sum(float(z['gap'])>r for z in f),sum(float(z['adjusted'])*12<.05 for z in f),
                  max(0,(float(f[0]['gap'])-r)/2)])
    print('fixed calibration',np.min(np.array(b)[1:,-2:].astype(float),axis=0))
    print('early',c[0])
    write('readout','time early mean lower upper min max above below',a)
    write('calibration','time min max min_upper max_lower claimed_min claimed_max above below',b)
    write('early6','time bound count_H count_Fisher bias',c)
    # A human-checkable exact dual relying on six frequencies.
    from exact import subs,L
    rows=[]
    for k,t in enumerate(names):
        d=json.loads((base/'integer-certificates'/f'{k}0.json').read_text())
        if d['positive']:continue
        v=np.zeros(204,dtype=int)
        for i,w in d['weights']:
            assert w==1
            j,r=divmod(i,14)
            p,x,q,y=np.unravel_index(j,(6,3,6,3))
            a=np.array(subs[r])
            rows.append([t,i,key(p,x,q,y),''.join(map(str,a)),int(a.sum()),int(a@raw[k,p,x,q,y].ravel()),N[k]])
            v+=L[i]
        assert not v.any()
    write('affine','time inequality operation mask cardinality count shots',rows)
if __name__=='__main__':checks()
