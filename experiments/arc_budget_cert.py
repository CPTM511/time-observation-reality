"""H. Outward-rounded finite certificates with no floating binomial evaluation.
Inputs arc_cert, arc_peak, arc_select are reproducible in this directory.
"""
import json
from flint import arb,ctx
ctx.prec=240
def Bin(n,p,r):
    # Returns Pr(X<=r) for a bank of n Bernoulli indicators.
    a=(1-p)**n
    ans=a
    for j in range(r):
        a*=p*(n-j)/((j+1)*(1-p))
        ans+=a
    return ans
def lower(n,Q,r,V,U,alpha):
    p=alpha+(1-alpha)*alpha
    A=1-Bin(n,p-alpha*V*(arb.pi()/Q)**2,r-1)
    cost=Q*(1-Bin(n,(1-alpha)*alpha+alpha*U**2,r-1))
    assert A>cost
    return dict(n=n,Q=Q,r=r,A=str(A),QB=str(cost),lower=str((A.sqrt()-cost.sqrt())**2))
def classical(inc,rho,V,U,C):
    m=inc['excluded_upto']
    n=inc['suffices']
    op=inc['ops']
    Q=op['Q']
    frac=arb(str(op['frac']))
    x=rho*rho
    ceiling=(C*((1+x)**m-1-m*x-m*(m-1)*x*x/2)/2).sqrt()
    a=rho*(1-V*(arb.pi()/Q)**2-arb('.01107'))
    b=rho*(U**2-arb('.01106'))
    z=b+(a-b)*frac
    assert a>z and z>b
    def err(d,excess):
        return (-n*d*d/(2*(1+rho*excess+16*d/3))).exp()
    fn=err(a-z,arb('14.2'))
    fp=Q*err(z-b,191)
    assert ceiling<arb('.8') and fn+fp<arb('.2')
    return dict(den=int(round(1/float(rho))),m=m,upper=str(ceiling),n=n,Q=Q,frac=str(frac),
        threshold=str(z),miss=str(fn),false=str(fp),achieved=str(1-(fn+fp)/2))
def main():
    data=next(t for t in json.load(open('arc_cert.json')) if (t['q'],t['h'])==(509,2))
    peaks=json.load(open('arc_peak.json'))
    plan=json.load(open('arc_select.json'))
    alpha=arb(1)/508
    U=arb('0.38')
    V=6690000000
    assert arb(peaks['J']['upper'])<U and arb(peaks['J']['curvature'])<V
    assert arb(peaks['w2'])<arb('0.01107') and arb(peaks['w2'])>arb('0.01106')
    assert arb(peaks['plus'])**2-1<191 and arb(peaks['minus']['upper'])**2-1<arb('14.2')
    # Unnormalized weights b are rounded down to integers. Six factors in sum P^2.
    # The normalized coefficient product mass has L1 change <= 12*m/mass.
    mass=arb(data['denominator'])
    P=arb(data['p2'])/mass**6+12*508/mass
    Cq=arb('0.0000117')
    Cc=arb('0.0000130')
    assert (P+alpha**3)/(1-alpha)**3<Cq and P+arb('0.01107')**3<Cc
    p=alpha+(1-alpha)*alpha
    n=plan['quant_lower']['n']
    r=plan['quant_lower']['trunc']
    t=1+507*alpha**2
    trunc=t**n*Bin(n,p*p/(alpha*t),r)
    ceiling=1-Bin(n,p,r)+(Cq*trunc/2).sqrt()
    assert ceiling<arb('.8')
    op=plan['quant_upper']['ops']
    achieve=lower(plan['quant_upper']['n'],op['Q'],op['thresh'],V,U,alpha)
    assert arb(achieve['lower'])>arb('.8')
    cls=[classical(c,rho,V,U,Cc) for c,rho in zip(plan['classical'],[alpha/2,alpha])]
    demo=lower(75000,2788452,261,V,U,alpha)
    for d in [508,1016]:
        x=arb(1)/d**2
        N=demo['n']
        demo['local_tv_max_'+str(d)]=str((Cc*((1+x)**N-1-N*x-N*(N-1)*x*x/2)/2).sqrt())
    plus=arb(peaks['plus'])
    eps=arb(3).sqrt()/2000
    Dlo=(-eps/16).exp()*((1+plus**2)/(1+arb(peaks['minus']['upper'])**2)).sqrt().sqrt()
    Dhi=(eps/16).exp()*((1+plus**2)/(1+arb('3.84')**2)).sqrt().sqrt()
    return dict(p2_max=str(P),size_ratio_bound=[str(Dlo),str(Dhi)],excluded=dict(n=n,r=r,TV=str(ceiling)),
        achieved=achieve,phase=cls,demo=demo)
if __name__=='__main__':print(json.dumps(main(),indent=2))
