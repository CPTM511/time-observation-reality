"""Held-out Brier-risk comparison for THREE concrete fitting rules."""
from latent import *
from rms import build,A,frame,sgn,strict
def project(p,q):
    d=build(0,q,p)
    z=np.array(d['x'],np.int64);n=d['den']
    for j in range(q+1):
        assert strict(np.einsum('i,ijk->jk',z*sgn**j,frame)+np.eye(32,dtype=np.int64)*n)
    return ((1+(A@z)/n)/4).reshape(324,4)
def score(p,r):
    return np.sum((p-r)**2)/len(p)
def trial(p,q,r,n):
    # loss q minus loss p, per setting. Positive if p predicts better.
    t=np.sum(q*q-p*p,axis=1,keepdims=True)-2*(q-p)
    assert abs(np.mean((r*t).sum(axis=1))-(score(r,q)-score(r,p)))<1e-12
    a=.94/max(1e-20,-t.min())
    return max(n*np.sum(r*np.log1p(t*a*s))for s in [.0001,.001,.01,.1,1.])
def run():
    rng=np.random.default_rng(170410)
    rows=[]
    for k,t in enumerate(names):
        u,v=split(raw[k],N[k],rng)
        for l,(a,b)in enumerate(((u,v),(v,u))):
            y={'PSD':project(a,0),'PPT':project(a,1),'bit':process(fitbit(a))[-1].reshape(324,4)}
            d=a.reshape(324,4);r=b.reshape(324,4)
            for i,j in combinations(y,2):
                p,q=y[i],y[j]
                f=trial(p,q,r,N[k]//2);g=trial(q,p,r,N[k]//2)
                h=log(600/.005)
                rows.append([t,l,i,j,score(d,q)-score(d,p),score(r,q)-score(r,p),f,g,h,i if f>h else j if g>h else 'inconclusive'])
        print(k,[(round(w[5]*1.e6,3),round(max(*w[6:8]),2),w[-1])for w in rows[-6:]],flush=True)
    write('risk','time fold p q train_q_minus_p test_q_minus_p logE_p logE_q threshold favors',rows)
if __name__=='__main__':run()
