"""Outward-rounded finite-source model comparison, no author code or scipy integral.
Use the manuscript's Poisson-summation and harmonic remainder estimates for continuum integrals.
Assume the two SI mass constants and every decimal in the constructive example are exact parameters.
"""
from flint import arb as R, ctx
from fractions import Fraction as F
from math import factorial
from na_model import spec,powerset,idx,x,full,emit
ctx.prec=112
p=R.pi()
h=R('6.62607015e-34')
vlight=R(299792458)
amu=R('1.66053906892e-24')
me=R('9.1093837139e-31')
d=R('133e-9')
L=R('.98375')
pi2=(2*p).sqrt()
gmult=[R(1),R('.99578')]
E=6
def dec(a):return R(str(float(a)))
def bins():
    mtab=[F(str(a)) /500 for a in spec[:,0]]
    wtab=[F(str(a)) for a in spec[:,1]]
    m=[]
    def f(a):return R(a.numerator)/a.denominator
    for j in range(600):
        a=mtab[0]+(mtab[-1]-mtab[0])*j/599
        if abs(a-170)<F(51,2):
            k=sum(x<=a for x in mtab)-1
            m.append((f(a),f(wtab[k]+(wtab[k+1]-wtab[k])*(a-mtab[k])/(mtab[k+1]-mtab[k]))))
    qm=sum(a*b for a,b in m)/sum(b for a,b in m)
    m=[(a,b,b*(R('.0518')*(a-qm)/R('14.66')).exp())for a,b in m]
    t=sorted([(R(2).sqrt()*(R(j)/20-1).erfinv())for j in range(1,40)]+[R(j)/2 for j in (-5,-4,-3,3,4,5)],key=float)
    assert all(a<b for a,b in zip(t,t[1:]))
    v=[]
    for j,x0 in enumerate(t):
        w=(t[min(j+1,len(t)-1)]-t[max(0,j-1)])*(-x0*x0/2).exp()/2
        v.append((158+9*x0,w,w*(-R('.01854')*x0).exp()))
    def normal(a):
        s=sum(z[1] for z in a)
        u=sum(z[2] for z in a)
        return [(t,w/s,e/u) for t,w,e in a]
    assert len(v)==45 and len(m)==52
    return normal(m),normal(v)
zgrid=[R(k)/20 for k in range(1,201)]
weights=[(-z*z/2).exp()/20 for z in zgrid]
def particles(m):
    M=m*amu
    rho=(3*M/(4*p*971)).root(3)/R('1.e-8')
    assert R('.38')<rho<R('.44')
    def kernel(z):
        J=((z).sin()-z*(z).cos())/(z*z)
        return J*J
    return rho,[w*kernel(z*rho) for w,z in zip(weights,zgrid)]
def damp(rho,rw,m,v):
    t=L/v
    a=d/R('1.e-8')*t*h/(m*amu*d*d)
    assert 6*a+2*rho<92
    pref=2*(2/p).sqrt()*(3*m*amu/(rho*me))**2*t/R('2.84e15')
    # On [0,infty), the infinite trapezoid remainder plus tail is below 1e-22.
    q=[1-((a*z).si()/(a*z)) for z in [R(k)/20 for k in range(1,1201)]]
    return [R(1)]+[(-pref*(sum(w*r for w,r in zip(rw,q[k-1::k]))+R('0 +/- 1e-22'))).exp() for k in range(1,E+1)]
def loss_matrix():
    masses,speeds=bins()
    P=[[dec(a)*1000/R(w) for a,w in zip(row,[560,540,575])]for row in powerset]
    A=[[[R(0) for row in P] for k in range(E+1)]for b in range(2)]
    rmax=R(0)
    for m,u0,u1 in masses:
        rho,rw=particles(m)
        cross=(R('.5837')*m.root(3)**2-R('1.5'))*R('4.24e-20')
        pol= -R('4.45e-30')*m*1000/R('22.9897')
        for v,w0,w1 in speeds:
            cph=8*pi2*pol*2*p/(h*vlight*v)
            cabs=8*d*cross/(pi2*h*vlight*v) # n0/2
            eff=damp(rho,rw,m,v)
            xi=L*h/(v*m*amu*d*d)
            tr=[(k*xi).sin_cos_pi() for k in range(E+1)]
            for i,wt in enumerate([u0*w0,u1*w1]):
                r=cabs*gmult[i]
                outer={}
                for ix,(p1,p2,p3) in enumerate(P):
                    a,b,c=r*p1,r*p2,r*p3
                    assert a*c/4<R('.51')
                    key=(str(p1),str(p3))
                    if key not in outer:
                        outer[key]=[a.bessel_i(j)*c.bessel_i(j)*(-(a+c)).exp() for j in range(E+1)]
                    ang=cph*p2
                    base=wt*(-b).exp()
                    for j,(s0,h0) in enumerate(tr):
                        left=(ang*s0-b*h0)/2
                        prod=left*(-ang*s0-b*h0)/2
                        middle=prod.hypgeom_0f1(2*j+1)*left**(2*j)/factorial(2*j)
                        A[i][j][ix]+=base*outer[key][j]*middle*(eff[j] if i else 1)
    return A
def kernel_margins(A):
    w=R('.71692')
    G=[[R(1)]+[w*(R('.68')/w)**(j*j)for j in range(1,E+1)],[R('.95943')**(j*j)for j in range(E+1)]]
    q=R('.51')
    rem=(2*q**7)/(factorial(7)**2*(1-q/64))
    assert rem<R('7.2e-10')
    zp=R('0 +/- 7.2e-10')
    Hp=R(0);Hb=R(0)
    Kp=R(0);Kb=R(0)
    absolute=R(0)
    totals=[R(0),R(0)]
    for row,I in enumerate(idx):
        N=dec(full[row])
        for pos in x[row]:
            theta=2*p*int(pos)/133-R('2.5')
            B=[R(1)]+[2*(j*theta).cos() for j in range(1,E+1)]
            v=[sum(B[j]*G[b][j]*A[b][j][I]for j in range(E+1))+zp for b in (0,1)]
            for i in (0,1):
                assert R('.065')<v[i]<R('.27')
                totals[i]+=N*v[i]
            a,c=v
            rate=(c-a)/a
            assert abs(rate)<R('3.36e-5')
            # Compute all Hellinger and KL expressions with stable interval formulas.
            absolute=absolute.max(abs(rate))
            p2=((c-a)/(c.sqrt()+a.sqrt()))**2
            g2=((c-a)/((1-c).sqrt()+(1-a).sqrt()))**2
            Hp+=N*p2
            Hb-=2*N*(-(p2+g2)/2).log1p()
            def loggap(x0):
                assert abs(x0)<R('.00004')
                return x0*x0*(R(1)/2-x0/3+x0*x0/4+R('0 +/- 1.4e-14'))
            b1=a*loggap(rate)
            r2=(a-c)/(1-a)
            Kp+=N*b1
            Kb+=N*(b1+(1-a)*loggap(r2))
    def show(t):return str(t)
    def classify(w):
        upper=(1+(-(-w).expm1()).sqrt())/2
        assert upper<R('.51')
        for rate0 in (R('.75'),R('.80'),R('.9')):
            assert -(1-rate0*rate0).log()/w>2000
        return dict(minus_log_affinity2=show(w),max_success=show(upper),sup=float(upper.upper()),rep_min_bounds=[show(-(1-rate0*rate0).log()/w)for rate0 in (R('.75'),R('.80'),R('.9'))])
    return dict(totals=list(map(show,totals)),max_fraction=show(absolute),info_p=show(Kp),info_b=show(Kb),poisson=classify(Hp),binomial=classify(Hb),rem=show(rem))
if __name__=='__main__':emit(kernel_margins(loss_matrix()))
