"""Frozen comparisons per plan_bath & plan_bath_overlap. Raw triplets overlap. Forward and backward scores use the same partition."""
from bath_data import *
import math
TRAIN=range(4);TEST=range(4,9);SEED=23122026
LAGS=[100,2,10,50,200,600,1000]
def xyz(v,l):
    return v[...,:-2*l],v[...,l:-l],v[...,2*l:]
def mom(v,l):
    x,y,z=[u/50 for u in xyz(v,l)]
    f=np.stack([np.ones_like(y),y,x,z,y**2,y**3],axis=-2)
    return f@f.swapaxes(-1,-2)
def fit(m,reverse=False,cubic=False,lag=False):
    i,j=(3,2)if reverse else (2,3)
    k=[0,1]+([4,5]if cubic else [])+([i]if lag else [])
    w=np.zeros(6);w[j]=1
    w[k]=-np.linalg.solve(m[np.ix_(k,k)],m[k,j])
    return w
def weights(m):
    return np.stack([fit(m,r,c,b) for r in [False,True] for c in [False,True] for b in [False,True]])
def square(m,w):
    return 2500*np.einsum("ki,...ij,kj->...k",w,m,w)
def change(r):
    r=np.array(r);e=r[...,0::2];g=e-r[...,1::2]
    return dict(MSE=r,gain=g,percent=100*g/e)
def ac(v,l):
    q=v-v.mean()
    return q[l:]@q[:-l]/((q@q)*(1-l/len(q)))
def mem(v,l,m):
    a,b=ac(v,l),ac(v,2*l)
    q=m/m[0,0];k=[2,3];h=[0,1]
    sub=q[np.ix_(k,k)]-q[np.ix_(k,h)]@np.linalg.solve(q[np.ix_(h,h)],q[np.ix_(h,k)])
    p=sub[0,1]/math.sqrt(sub[0,0]*sub[1,1])
    fitp=change(square(q,weights(q)))['percent']
    assert abs(p*p*100-fitp[0])<2e-9 and abs(fitp[0]-fitp[2])<2e-9
    return dict(a=a,b=b,D=b-a*a,rho=(b-a*a)/(1-a*a),partial=p,gain_insample=fitp)
def bins(v,l,tr):
    y=v[list(tr),l:-l]
    return np.quantile(y,[.25,.5,.75])
def table(v,l,edges):
    b=np.array(edges);d=len(b)+1
    x,y,z=xyz(np.searchsorted(b,v,side='right'),l)
    q=d*(d*x+y)+z
    return np.stack([np.bincount(u,minlength=d**3)for u in q.reshape(-1,q.shape[-1])]).reshape((*v.shape[:-1],d**3))
def rev(t):
    d=round(t.shape[-1]**(1/3))
    return t.reshape(*t.shape[:-1],d,d,d).swapaxes(-1,-3).reshape(t.shape)
def overlap(t):
    q=rev(t);n=t.sum(-1)
    tv=np.abs(t-q).sum(-1)/(2*n)
    # 1-B from squared differences, verify with Minkowski norm and triangle bounds
    h=((np.sqrt(t)-np.sqrt(q))**2).sum(-1)/(2*n)
    a=(t+q)/2;b=(t-q)/2
    b1=np.sqrt(a**2-b**2).sum(-1)/n
    assert np.all(abs(1-h-b1)<1e-12) and np.all(h<=tv+1e-12) and np.all((1-h)**2+tv**2<=1+2e-12)
    return tv,h
def crossing(h,d):
    if h==0:return None
    if h==1:return 1
    k=max(1,math.ceil(math.log(d)/(2*math.log1p(-h))))
    return k
def stats(t,train):
    s=np.sign(train-rev(train))
    tie=t@(s==0).astype(int);win=t@(s>0).astype(int)
    n=t.sum();tv,h=overlap(t);loss=n-tie-win
    assert (t+rev(t))@s==0
    return dict(n=n,win=win,loss=loss,tie=tie,success=(win+tie/2)/n,TV=tv,B=1-h,H2=h,firstF=crossing(h,.5),firstR=crossing(h,4*(1-.99**2)),counts=t)
def direction(t,tr,te):
    train=t[list(tr)].sum(0);test=t[list(te)].sum(0)
    return dict(train=stats(train,train),test=stats(test,train),each=[stats(u,train)for u in t])
def mainfit(v,l,tr,te,m=None,extra=True):
    if m is None:m=np.array([mom(u,l)for u in v])
    w=weights(m[list(tr)].sum(0))
    r=square(m,w)/m[:,0,:1]
    avg=change(r[list(te)].mean(0))
    edges=bins(v,l,tr)
    cells={'quartiles':edges}
    if extra:cells.update(zero=[0],thresh=[75])
    directions={k:direction(table(v,l,b),tr,te)for k,b in cells.items()}
    out=dict(lag=l,weights=w*50,avg=avg,cut=edges,directions=directions)
    if extra:out.update(each=change(r),mem=[mem(u,l,M)for u,M in zip(v,m)])
    return out
def split(v,l):
    r=mainfit(v,l,TRAIN,TEST)
    return r
def leaveone(v,l=100):
    m=np.array([mom(u,l)for u in v])
    out=[]
    for i in range(len(v)):
        a=mainfit(v,l,[p for p in range(len(v))if p!=i],[i],m,False)
        out.append(dict(held=i+1,avg=a['avg'],cut=a['cut'],rank=a['directions']['quartiles']['test']))
    return out
def cycle(rng):
    v=np.cumsum(rng.choice([1,0,-1],size=(9,360000),p=[.6,.3,.1]),axis=1)%3
    # independent uniform phase
    v=(v+rng.integers(3,size=(9,1)))%3
    t=table(v,1,[.5,1.5])
    p=np.array([.3,.6,.1])
    q=np.array([p[(y-x)%3]*p[(z-y)%3]/3 for x in range(3)for y in range(3)for z in range(3)])
    d=direction(t,TRAIN,TEST)
    d['analytical']=stats(q,q)
    d['negative']=direction(t+rev(t),TRAIN,TEST)
    return d
def run():
    a,_=data()
    v=center(a)
    return dict(primary=[split(v,l) for l in LAGS],otheraxis=split(center(a,1),100),honestcenter=split(center(a,0,36000),100),leave=leaveone(v),control=cycle(np.random.default_rng(SEED)))
if __name__=='__main__':put(run())
