"""All positive independent fluxes. A union of null acceptance sets is deliberately nonconvex.
A deterministic path bound on Gaussian failure probabilities; no multivariate tail simulation is needed.
"""
from jet_ratio import *
from scipy.integrate import quad
def chain(C,means,alpha=.05):
    b=ndtri(1-alpha)-np.array(means)
    losses=[ndtr(b[0])]
    for j in range(1,len(b)):
        r=C[j-1,j]
        assert abs(r)<1.-1.e-12
        f=lambda y:math.exp(-y*y/2)/math.sqrt(2*math.pi)*ndtr((r*y-b[j-1])/sqrt(1-r*r))
        # current failure while previous rejected
        u,er=quad(f,-12,b[j],epsabs=1.e-11,epsrel=1.e-10,points=[b[j-1]] if -12<b[j-1]<b[j] else None)
        assert er<1.e-8
        losses.append(u+er+2.e-12)
    return dict(lower=1-sum(losses),misses=losses,upper_for_chain=1-float(max(ndtr(b))))
def run_set(R,H):
    L=[.5,2/3,.8,1/1.1,1/1.04]
    B=[0.]+L+[1.]+[1/q for q in L[::-1]]+[float('inf')]
    vec=[];rows=[]
    for u,v in zip(B,B[1:]):
        rows.append(runratio(R,H,0,(u,v),vec))
    M=np.array(vec)
    C=(M@M.T.conj()).real
    assert np.max(abs(C.diagonal()-1))<1e-9
    means=[r['low']for r in rows]
    observed=[r['measured']for r in rows]
    stats={str(k):chain(C,np.array(means)/k) for k in [.85,1.,1.2,1.5]}
    return dict(R=R,H=H,rows=rows,corr=C.tolist(),endpoints=B[:-1]+['inf'],power=stats,observed=observed,means=means)
if __name__=='__main__':
    import sys
    R=int(sys.argv[1])
    print(json.dumps(run_set(R,R/2),allow_nan=False))
