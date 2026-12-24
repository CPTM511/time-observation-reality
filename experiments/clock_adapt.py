"""Simulated repeated four-bit clock readout. The controller has no access to tau.
No observations or human participants. See plan_adapt.md.
"""
from pathlib import Path
import numpy as np
from scipy.special import expit
from scipy.stats import binomtest
import json
HERE=Path(__file__).resolve().parent
S=np.array([1,-1,-1,1])
class Blind:
    """Past bits and the prescribed starting common setting are the only inputs."""
    def __init__(self,m,Omega):
        self.logg=np.full((m,4),np.log(float(Omega)))
        self.total=np.zeros(m)
        self.steps=0
        self.stat=np.zeros(m)
        self.baseline=np.zeros(m,dtype='int32')
    def next(self,bits):
        k=bits.sum(axis=1,dtype='int64')
        h=np.clip((self.total+2)/(4*self.steps+4),.5,.6)
        a=h/(1-h)
        lg=np.log((a**4+4*a+1)/6)
        self.stat+=np.where(k==4,4*np.log(a)-lg,np.where(k<2,k*np.log(a)-lg,0))
        self.baseline+=np.array([-3,-1,0,0,5],dtype='int32')[k]
        self.steps+=1
        self.total+=k
        self.logg-=(4/(5+self.steps)**.78)*S*(bits-(k*.25)[:,None])
def show(x):
    m=int(sum(x));t=binomtest(m,len(x))
    return dict(hits=m,rate=m/len(x),interval=list(t.proportion_ci(method='exact')))
def simulate(truth,M,Omega,seed):
    b=Blind(M,Omega)
    rng=np.random.Generator(np.random.PCG64(seed))
    target=np.log(truth)
    old=2*target@S/4
    event=np.zeros(M,dtype=bool)
    alt=event.copy()
    low=Omega;high=Omega
    path=[]
    for n in range(1,2001):
        theta=2*(b.logg+target)*S
        v=rng.random((M,4))<expit(theta)
        b.next(v)
        alt|=b.baseline>=48
        event|=b.stat>=np.log(100)
        low=min(low,np.exp(b.logg.min()))
        high=max(high,np.exp(b.logg.max()))
        if n in [1,10,25,50,100,200,300,400,500,750,1000,1500,2000]:
            assert max(abs(b.logg@S))<1.e-10
            # theta is the setting in force at the start of trial n
            path.append(dict(n=n,optimal=show(event),simple=show(alt),
                          mean_log_rate=float(b.stat.mean()/n),
                          median_max_abs_logit_error=float(np.median(abs(theta-old).max(axis=1))),
                          max_abs_logit_error=float(abs(theta-old).max()),
                          min_used_or_proposed=float(low),max_used_or_proposed=float(high)))
    return dict(tau=list(truth),replicates=M,Omega0=Omega,rng='PCG64',seed=seed,points=path)
def main():
    t=json.loads((HERE/'bridge_exact.json').read_text())['times']
    y=np.array([t[i] for i in ('bc','ac','bd','ad')])
    # null at closure R=1. Positive adjacent gaps would force R<1.
    n=y.copy();n[3]=n[1]*n[2]/n[0]
    out=dict(kind='adaptive synthetic experiments with fixed true geometry',
        target=simulate(y,16384,1,92115),null_boundary=simulate(n,16384,1,92116),
        stress=simulate(y,4096,1000,92117))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
