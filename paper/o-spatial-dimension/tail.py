"""Exact worst unrepresented posterior mode for the constant leakage scale.
The word exact refers to the analytic optimization, not posterior accuracy."""
from siren import *
from scipy.special import ndtr
def logshape(y,A):
    t=np.log(y/center)+2*scatter**2
    return -3*log(A)-.5*((t-log(A))/scatter)**2+2*scatter**2-2*log(center/40.)
def kernel(y,A):
    return np.exp(logshape(y,A))
def extrema(A,tau):
    # Solve derivative equation in log distance. Exactly one extremum
    # to the left of zero and one to the right of log A, for A>1.
    a=log(A);v=scatter**2
    def root(t):
        return (t-a)*exp(-3*a+(2*a*t-a*a)/(2*v))-tau*t
    # avoid exponents/roundoff at roots extremely close to the means
    left=-.7
    while root(left)<0:left*=2
    x=brentq(root,left,0.,xtol=1.e-15)
    u=brentq(root,a,a+.7,xtol=1.e-15)
    y=center*np.exp(np.array([x,u])-2*v)
    val=kernel(y,A)-tau*kernel(y,1)
    return y,val
def threshold(y,A,tau):
    loc,d=extrema(A,tau)
    W=kernel(y,A);Z=kernel(y,1)
    a=W.mean()-tau*Z.mean()
    i=int(a<0)
    p=a/(a-d[i])
    remain=-d[i]/(a-d[i])
    assert 0<=p<=1 and abs(remain+p-1)<1.e-12
    def value(x):
        return (remain*W.mean()+p*kernel(x,A))/(remain*Z.mean()+p*kernel(x,1))
    assert abs(value(loc[i])-tau)<2.e-11
    grid=np.geomspace(.1,200,12000)
    assert np.min((value(grid)-tau)*np.sign(a))>-1.e-11
    return [W.mean()/Z.mean(),('raise' if i else 'lower'),p,remain,loc[i],d[i]]
def integrated(y,left,right,power):
    # Exact under the stated empirical posterior and Gaussian modulus model.
    mu=np.log(y/center)
    sigma=scatter
    k=mu+power*sigma*sigma
    def primitive(a):
        return ndtr((log(a)-k)/sigma)
    return (primitive(right)-primitive(left))*(40/y)**2*np.exp(power*mu+.5*(power*sigma)**2)*np.sqrt(2*np.pi)*sigma
def robust(y):
    # Check effect of an arbitrary tail if it lies below x0. For A>=1,
    # the kernel on [0,x0] is increasing as long as x0 < center*exp(-2s^2).
    x0=25.
    a=kernel(y,1.)
    L=kernel(x0,1.)
    assert abs(kernel(y,1.0)-reweight(y)).max()<1.e-12
    for A in [1.05,1.1,1.15,1.2,1.25,1.3,1.4,1.5]:
        W=kernel(y,A)
        assert max(abs(W-reweight(y,a=A)))<2.e-11
        E=kernel(x0,A)
        for p in [.01,.05,.20,.50]:
            u=W.mean();v=a.mean()
            lo=u/(v+p*L/(1-p))
            hi=(u+p*E/(1-p))/v
            yield [A,x0,p,u/v,lo,hi,hi-lo]
def run():
    counts=[];test=[];tail=[];audit=[]
    inputs=list(csv.DictReader((out/'prior.csv').open()))
    for spin in h:
        y,c=read17(spin)
        for A in [1.01,1.025,1.05,1.1,1.15,1.2,1.225,1.25,1.3,1.35,1.4,1.5]:
            for tau in [.1,.2,.5,1.]:
                row=[spin,A,tau,*threshold(y,A,tau)]
                counts.append(row)
                if tau==.1 and A in [1.2,1.25,1.3]:print('stress',*row)
        tail.extend([[spin,*u]for u in robust(y)])
        for r in inputs:
            if r['spin']!=spin:continue
            left,right,k=map(float,[r['low'],r['high'],r['power']])
            J=integrated(y,left,right,k)
            q=[]
            for f in [.05,.5,.9,.95]:
                fun=lambda a:np.mean(integrated(y,left,a,k))-f*J.mean()
                q.append(brentq(fun,left,right))
            err=max(abs(np.array(q)-np.array([float(r[s])for s in ['q05','q50','q90','q95']])))
            norm=log(right/left)if k==-1 else (right**(k+1)-left**(k+1))/(k+1)
            B=J.mean()/(kernel(y,1.).mean()*norm)
            test.append([spin,left,right,k,*q,err,B,neff(J)])
            assert err<1.e-4
            if left==1 and right==1.5:print('exact conditional',test[-1])
        # Independently invert y=f(x) using a scalar bisection, and compare
        # analytic Jacobians with a central finite difference.
        for d,n,R,a0 in [(5,1,70,1),(6,.5,500,.97),(8,4,18,1.03),(4,1,10,1)]:
            b=(d-4)/2
            def f(x):return a0*x*(1+(x/(R*(1+z)))**n)**(b/n)
            target=y[::13]
            xv=np.array([brentq(lambda x:f(x)-q,0,2*q) for q in target])
            J=2.e-5*xv/(f(xv*(1+1e-5))-f(xv*(1-1e-5)))
            ref=np.exp(-.5*(np.log(xv/center)/scatter)**2)*J*(40/target)**2
            own=reweight(target,d,R,n,a0)
            err=np.max(abs(ref-own))/np.max(own)
            assert err<1.e-7
            audit.append([spin,d,n,R,a0,len(xv),err])
    save('missing','spin A target nominal direction fraction retained distance extreme',counts)
    save('integral','spin low high power q05 q50 q90 q95 error ratio_average ESS',test)
    save('small','spin A limit fraction nominal lower upper width',tail)
    save('jacobian','spin D n Rc calibration checked relative_error',audit)
if __name__=='__main__':run()
