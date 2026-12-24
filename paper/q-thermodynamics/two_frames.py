"""Read one coordinate at the start and midpoint of the same realization.
Rigorous Gaussian test probabilities using lower bounds on the lag covariance.
r=.001 is prescribed. Each roll of the experiment starts from equilibrium."""
from flint import arb,ctx
from scipy.stats import chi2
from protocol import *
def pair(v,g,u,n):
    d=v-g*g
    h=(u-v)/(2*(d*u).sqrt())
    if n==1:return arb(1)/2+h.atan()/arb.pi()
    z=(h+(1+h*h).sqrt())**2
    return (z/(1+z)).beta_lower(arb(n)/2,arb(n)/2,regularized=True)
def rate(p,n,k):
    return p.beta_lower(k,n-k+1,regularized=True)
def run():
    ctx.prec=170
    Q=arb(2)/7;T=arb(100)/419;r=arb(1)/1000;K=arb(5)/2
    A=(1-Q).sqrt();B=(1+Q).sqrt();d=2-A-B;w=Q.asin()
    va=1-(w/2).sin();vb=((1+A)/2)**2
    z=(w/4).cos()**2;assert (vb-z*va).contains(0)
    # Strength of the perturbation of k_i vs its uncoupled counterpart
    err=r*r*K*d/(2*(1-Q))
    assert (1-B*(B-1)/T)/B**2>err and (1+(1-A)*A/T)/A**2<K-err
    assert (1+w/(2*T))/(1-Q)<K and 1-w/(2*T)>0
    ga=va.sqrt()*(-T*((w/2).tan()+1/(w/2).cos()-1)/w).exp()
    gb=vb.sqrt()*(-T/(2*vb.sqrt())-T*err/2).exp()
    ln=[['model',x,t.str(24)]for x,t in [
        ('A_mid',va),('B_mid',vb),('var_ratio',z),('upper_k_shift',err),
        ('A_lag_lower',ga),('B_lag_lower',gb),('max_symmetric_scale_error',(1-z.sqrt())/(1+z.sqrt()))]]
    # Prove necessary and sufficient integer by separator thresholds.
    n=621112
    for i in [n-1,n]:
        h=arb(i)/2
        threshold=arb(float((chi2.ppf(.05,i)+float(z)*chi2.ppf(.90,i))/2))
        p=1-(threshold/2).gamma_upper(h,regularized=True)
        q=1-(threshold/(2*z)).gamma_upper(h,regularized=True)
        if i<n:assert p>arb('0.05') and q<arb('0.90')
        else:assert p<arb('0.05')and q>arb('0.90')
        ln.extend([[i,k,x.str(23)]for k,x in [('single_threshold',threshold),('alpha',p),('power',q)]])
    u=arb('0.85311')
    p=pair(va,ga,u,1);q=pair(vb,gb,u,1)
    for n in [283000,300000,350000,500000]:
        alpha=pair(va,ga,u,n);power=pair(vb,gb,u,n)
        assert alpha<arb('0.05') and power>arb('0.90')
        ln.extend([[n,k,x.str(23)]for k,x in [('ratio_alpha_ub',alpha),('ratio_power_lb',power)]])
    k=350000;n=700000
    alpha=rate(p,n,k);power=rate(q,n,k)
    assert alpha<arb('0.05') and power>arb('0.90')
    ln.extend([[n,k,x.str(23)]for k,x in [('sign_p_ub',p),('sign_q_lb',q),
                  ('sign_alpha_ub',alpha),('sign_power_lb',power)]])
    save('two_frames','condition metric enclosure',ln)
    # adverse relative gain error (one unknown value fixed across trials)
    # if |gain_ratio-1|<=D, alpha worst when the gain falls under A
    rows=[]
    for n in [283000,300000,350000,500000]:
        for ppm in [0,1,5,10,25,50,100,250,500,1000,1200]:
            D=arb(ppm)/10**6
            a=pair(va,ga,u/(1-D)**2,n)if u/(1-D)**2<va else arb(1)
            b=pair(vb,gb,u/(1+D)**2,n)if u/(1+D)**2>vb else arb(0)
            rows.append([n,ppm,float(a),float(b),int(a<arb('.05')and b>arb('.90'))])
    save('gain','n ppm null_upper alt_lower certified',rows)
if __name__=='__main__':run()
