"""Design-stage probabilities for four ideal clocks. Not a physical experiment.
One trial is a group of four independent binary readouts conditional on a geometry.
Crossing probabilities by deterministic forward recursion. No optional fitting.
"""
from fractions import Fraction as F
from math import comb,sqrt,log,exp,ceil,pi
from pathlib import Path
from itertools import product
import json
import numpy as np
from scipy.stats import hypergeom,nchypergeom_fisher,binom
root=Path(__file__).absolute().parent
s=np.array([-3,-1,0,0,5])
mainbase=F(11009,10000)
threshold=48
def match(x):
    # order (BC,AC,BD,AD), x=Ω * true elapsed proper time
    z=x*x/(1+x*x)
    z[[1,2]]=1-z[[1,2]]
    return z
def probability(p):
    q=np.array([1.])
    for u in p:q=np.convolve(q,[1-u,u])
    return q
def ready(c,base):
    # c >= 1 upper bound on unsquared cross ratio of response scales.
    # Sufficient and necessary for this score at the balanced extremum
    return (base**5-1)+(base**-3-1)/c**2+4*(base**-1-1)/c**1.5
def barrier(n,base,delta):
    # deterministic upper envelope for the TV-perturbed process
    if delta==0 and base==float(mainbase):return threshold
    return ceil((log(100)+n*log(1+delta*(base**5-base**-3)))/log(base))
def evaluate(q,steps=(50,100,200,300,400,500,750,1000,1500,2000),base=float(mainbase),delta=0):
    assert min(q)>=0 and abs(sum(q)-1)<2.e-15
    probs=np.ones(1)
    mass=0.;history={}
    for n in range(1,steps[-1]+1):
        tmp=np.zeros(len(probs)+8)
        for jump,u in ((0,q[0]),(2,q[1]),(3,q[2]+q[3]),(8,q[4])):
            tmp[jump:jump+len(probs)]+=u*probs
        k=3*n+barrier(n,base,delta)
        mass+=sum(tmp[k:])
        probs=tmp[:k]
        if n in steps:
            assert abs(probs.sum()+mass-1)<2.e-12
            history[n]=mass
    return dict(per_round=q.tolist(),score_mean=float(s@q),base=base,
                TV_allowance=delta,at_or_before=history)
def exact_positive_rate(R,H=1000):
    # Compare a different rule using only patterns K=0,4; fixed number H of trials.
    h=sqrt(R)/(1+sqrt(R))
    info=h**4+(1-h)**4
    y=np.arange(H+1)
    k=binom.isf(.01,y,.5)+1
    assert np.all(binom.sf(k-1,y,.5)<=.01000000001)
    return dict(rounds=H,p_info=info,p_plus_given_info=R**2/(1+R**2),
                reject=float(binom.pmf(y,H,info)@binom.sf(k-1,y,R**2/(1+R**2))))
def fish(R):
    # design: condition symmetrically on row/column margins m
    rows=[]
    for m in (25,50,100,200,400,800,1600):
        k=int(hypergeom.isf(.01,2*m,m,m))+1
        z=np.arange(0,m+1)
        def tail(t):
            w=[comb(m,int(j))**2 for j in z]
            # Work with logs for the floats; separately certify critical count with integers.
            assert sum(w[k:])*100<=sum(w)<sum(w[k-1:])*100
            a=np.array([log(v)+j*log(t) for j,v in enumerate(w)])
            x=np.exp(a-a.max())
            prob=x[k:].sum()/x.sum()
            assert abs(nchypergeom_fisher.sf(k-1,2*m,m,m,t)-prob)<5.e-9
            return float(prob)
        rows.append(dict(row_margin=m,all_counts=2*m,critical_AD=k,central=tail(1),noncentral=tail(R)))
    return rows
def main():
    t=json.loads((root/'bridge_exact.json').read_text())['times']
    b,e,d,f=y=np.array([t[k] for k in ('bc','ac','bd','ad')])
    R=b*f/(e*d)
    x=np.array([1,-1,-1,1])
    x=R**(x*.25);freq=x/y;h=sqrt(R)/(1+sqrt(R))
    assert abs(freq[0]*freq[3]/freq[1]/freq[2]-1)<1e-14
    assert max(abs(match(x)-h))<1.e-14
    # Exact certificate for type I error, no numerical freedom at the threshold.
    a=mainbase
    assert a**5+4/a+1/(a**3)<6 and a**(threshold-1)<100<=a**threshold
    q=probability(match(x));n=np.array([comb(4,j) for j in range(5)])
    active=np.array([0,1,4])
    score=q/n*(6/q[active].sum());score[[2,3]]=1
    q0=q/score
    assert min(q0-q0[4]*n)>-1.e-14 and abs(q0.sum()-1)<1.e-14
    assert np.max(score[:4])<=1 and abs(n@score-16)<1e-14
    qbad=np.array([0.,.68,0.,0.,.32])
    cases=dict(target=evaluate(q),balanced_null_limit=evaluate(n/16),
              endpoint_rates_1p2=evaluate(probability(match(x*1.2))),
              endpoint_rates_2=evaluate(probability(match(x*2))),
              same_rate=evaluate(probability(match(y/np.exp(np.mean(np.log(y)))))),
              correlated_failure=evaluate(qbad))
    for c,g in [(1.02,1.09),(1.05,1.075),(1.1,1.051)]:
        assert ready(c,g)<-1e-5
        cases['guard_for_cmax_'+str(c)]=evaluate(q,base=g)
    delta=4*(4*exp(-14)+1/(3*128**2))
    cases['finite_window_guard_only']=evaluate(q,delta=delta)
    # explicitly truncated, equally spaced finite spectra, exact geometric characteristic
    # K = 14, x dimensionless, 1792 levels
    def finite(x):
        q=exp(-14)
        return ((1-q)**2+4*q*np.sin(7*x)**2)/(1-q)**2/(1+(np.sin(x/256)/np.sinh(1/256))**2)
    def fprob(x):
        z=finite(x)
        z[[0,3]]=1-z[[0,3]]
        return z
    cases['finite_spectrum']=evaluate(probability(fprob(x)),delta=delta)
    grid=np.linspace(0,pi*128,100001)
    err=np.max(np.abs(finite(grid)-1/(1+grid**2)))
    assert err<delta/4
    # Worst-case limits for the calibration-matched null, including adaptive mixtures.
    print(json.dumps(dict(kind='design calculation. All inputs synthetic',true_times=list(y),
          R=R,scaled_x=list(x),omega=list(freq),h=h,at_starting_point=threshold,
          typeI_bound=float(a**-threshold),score_base_exact=str(a),crossing_score=threshold,
          score_increment=list(map(int,s)),power_and_controls=cases,
          log_optimal_factor=score.tolist(),mean_log_optimal=float(q@np.log(score)),
          mean_log_integer=float(q@s)*log(float(a)),conditional_patterns=exact_positive_rate(R),
          finite_spectrum=dict(dimension=1792,step=1/128,window=128*pi,
          TV_bound_on_all_four=delta,max_single_clock_grid_error=float(err)),
          poisson_conditional=fish(R)),indent=2))
if __name__=='__main__':main()
