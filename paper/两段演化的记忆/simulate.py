"""Conditional model checks. Simulated under the fitted parameters rather than
a uniform test over the composite null. No synthetic shot is part of the data."""
from latent import *
from estimate import *
from rank import arr
import sys
W=linmap(single_axis(2))
U=linmap()
def estimate(r,L):
    d=r.reshape(6,3,6,3,2,2)
    a=regroup(d)
    p=a/(a.sum(axis=(-1,-2),keepdims=True) if L is W else a.sum()/324)
    return project(inversion(p,L))
def bit(k):
    v=fitbit(raw[k]/N[k]);return process(v)[-1]
def product(k):
    X=estimate(raw[k],U).reshape(4,4,4,4)
    yz=np.kron(np.trace(X,axis1=1,axis2=3),np.trace(X,axis1=0,axis2=2))
    assert np.max(abs(metrics(yz)[[0,1,3]]))<1.e-10 and metrics(yz)[2]>=-1.e-10
    r=regroup(forwards(yz))
    assert np.min(r)>0
    return r.reshape(18,18,2,2)
def sing(y):
    Q=arr(y)
    a=Q.sum(-1)
    w=np.sqrt(a.min(axis=1))
    p=Q[:,:,0]/a
    return np.linalg.svd((p-np.average(p,weights=w*w,axis=0))*w[:,None],compute_uv=False)[:4]
def run(k,count=1200,refit=320):
    tag=names[k];n=int(N[k])
    y=raw[k].reshape(18,18,2,2)
    rows=[];summary=[]
    for key,P in [('bit',bit(k)),('fixed',product(k))]:
        rng=np.random.default_rng(245811+k+(key=='fixed')*30)
        data=[]
        for t in range(-2,count):
            r=y if t==-2 else P*n if t==-1 else rng.multinomial(n,P.reshape(324,4)).reshape(18,18,2,2)
            g=metrics(estimate(r,W))[:2]
            D=sing(r)
            s=['','']
            if t<refit and key=='bit' and t!=-1:
                z=process(fitbit(r/n))[-1]
                s=stats(r/n,z,n)[2:]
            rows.append([tag,key,t,*g,*D,*s]);data.append([*g,*D,*s])
        for h,c in enumerate('D N sv1 sv2 sv3 sv4 deviance pearson'.split()):
            x=data[0][h];tr=data[1][h]
            if x=='':continue
            a=np.array([v[h]for v in data[2:]if v[h]!=''])
            summary.append([tag,key,c,x,tr,len(a),a.mean(),a.std(),*np.quantile(a,[.025,.5,.975]),sum(a>=x),sum(a<=x)])
            if c in ['N','D','sv2','deviance']:print(k,key,c,np.r_[x,np.nan if tr==''else tr,a.mean(),a.std()].round(6),sum(a>=x),flush=True)
    write(f'mc{k}','time model trial D N sv1 sv2 sv3 sv4 deviance pearson',rows)
    write(f'mcheck{k}','time model field observed infinite trials mean sd q025 median q975 at_or_above at_or_below',summary)
if __name__=='__main__':
    for k in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(10)):run(k)
