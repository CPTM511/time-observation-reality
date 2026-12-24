"""A conditional test of minimum affine dimension, with a held-out random
projection. No assignment of a preparation or a measurement to a Bloch axis."""
from tests import split
from program import *
from scipy.optimize import brentq
def penalty(s,j):
    q=4*s*s/j
    return max(0,j*(q-1-np.log(q))/2) if q>1 else 0.
num=10*3*2*17
cuts=np.log([num/.05,num*6/.05])
critical={j:[brentq(lambda t:penalty(t,j)-a,.5*np.sqrt(j),30)for a in cuts]for j in range(1,18)}
def arr(a):
    return a.reshape(6,3,6,3,2,2).transpose(0,1,4,2,3,5).reshape(36,18,2)
def stats(train,test):
    M=test.sum(axis=-1)
    wt=np.sqrt(M.min(axis=1))
    assert min(wt)>0
    def mat(A):
        den=A.sum(axis=-1)
        p=np.divide(A[:,:,0],den,out=np.zeros_like(den,dtype=float)+.5,where=den>0)
        return wt[:,None]*(p-np.average(p,axis=0,weights=wt**2))
    R=mat(train);B=mat(test)
    U,s,V=np.linalg.svd(R,full_matrices=False)
    assert max(np.max(abs(U.T@U-np.eye(18))),np.max(abs(V@V.T-np.eye(18))))<1.e-12
    W=U.T@B@V.T
    assert np.max(abs(U[:,:17].T@wt))<1e-7
    norm=np.sqrt(np.sum(wt**2)*18)
    for j in range(1,18):
        t=np.linalg.svd(W[:j,:j],compute_uv=False)[-1]
        c,d=critical[j]
        yield [j,int(M.min()),s[j-1],t,penalty(t,j),c,d,t>c,t>d,max(0,(t-d)/norm)]
def run():
    rng=np.random.default_rng(170410)
    rows=[];summary=[]
    for k,tag in enumerate(names):
        a,b=(arr(np.rint(p*(N[k]/2)).astype(int))for p in split(raw[k],N[k],rng))
        assert np.array_equal(a+b,arr(raw[k]))
        for symbol,idx in [('both',slice(None)),('plus',slice(0,None,2)),('minus',slice(1,None,2))]:
            S=[]
            for i,(tr,te)in enumerate(((a,b),(b,a))):
                s=list(stats(tr[idx],te[idx]))
                rows.extend([[tag,symbol,i,*r]for r in s]);S+=s
            lo=max([0]+[r[0]for r in S if r[7]])
            low=max([0]+[r[0]for r in S if r[8]])
            top=[max(r[9] for r in S if r[0]>=j)for j in (1,2,4,9)]
            summary.append([tag,symbol,lo,low,low+1,int(np.ceil(np.sqrt(low+1))),*top])
            print(k,symbol,lo,low,(np.array(top)*100).round(4))
    write('rank','time table fold direction min_n train test neglog_bound threshold threshold6 reject reject6 bias6',rows)
    write('rank_summary','time table affine affine6 labels6 quantum_dim6 bias0_6 bias1_6 bias3_6 bias8_6',summary)
if __name__=='__main__':run()
