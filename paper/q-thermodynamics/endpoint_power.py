"""Finite-sample Neyman-Pearson lower and upper certificate for a pair of
centred Gaussian endpoints with equal known variances, rho=0 vs specified rho.
This certifies a measuring sensitivity, not a property of the archived data."""
from protocol import *
from flint import arb,ctx
def quantile(p):
    return arb(2).sqrt()*(2*p-1).erfinv()
def bound(rho,n,strict):
    # strict=True certifies sufficiency, strict=False tests necessary condition
    eps=arb(2)/arb(n).sqrt()
    assert 0<eps<arb(1)/20
    if not strict:eps=-eps
    y=arb(n).sqrt()*rho-(1+rho**2).sqrt()*quantile(arb(19)/20+eps)
    return y-(1-rho**2)*quantile(arb(9)/10+eps)
def bracket(rho):
    assert 0<rho<arb('0.015')
    guess=((quantile(arb(19)/20)*(1+rho**2).sqrt()+
            quantile(arb(9)/10)*(1-rho**2))/rho)**2
    hi=int(float(guess)*3);lo=int(float(guess)*.3)
    edges=[]
    for strict in [False,True]:
        a,b=lo,hi
        assert bound(rho,a,strict)<0<bound(rho,b,strict)
        while b-a>1:
            c=(a+b)//2;d=bound(rho,c,strict)
            if d>0:b=c
            else:assert d<0;a=c
        edges.append(b)
    lower,upper=edges
    # The proof only uses the two certified signs, not monotonicity of the
    # Berry-Esseen bounds. More data cannot worsen the best attainable errors.
    L=bound(rho,lower-1,False);U=bound(rho,upper,True)
    assert L<0<U and lower<=upper
    kl=-(1-rho*rho).log()/2
    mf=(arb(19)/20*(19/arb(2)).log()+arb(1)/20*(1/arb(18)).log()) # reverse
    mr=(arb(9)/10*arb(18).log()+arb(1)/10*(2/arb(19)).log())
    rev=rho**2/(1-rho**2)-kl
    ndata=max(mr/kl,mf/rev)
    assert ndata<=upper
    return [float(rho),float(ndata),lower,upper,float(L),float(U),float(guess)]
if __name__=='__main__':
    ctx.prec=180
    rows=[]
    for x in ['1.431436e-6','1.431435e-6','1e-7','1e-6','1e-5','1e-4','1e-3','0.002','0.005','0.01']:
        c=arb(x);sig=(1-(arb(2)/7)**2).sqrt()
        result=bracket(c/sig)
        if not rows:print(result)
        rows.append([x,*result])
    save('endpoint_power','covariance rho kl_lower n_lower n_upper necessary_test sufficient_test normal_approx',rows)
