"""Compare all eigenvalue pairs against the action, without taking a log
of a floating-point eigenvalue. Report residuals on several scales."""
from bridge import *
from spectrum import one_root, correlation as corr, verify
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from flint import arb as A,ctx
from time import perf_counter

def action(B,a=1.):
    x=B/a
    assert 0<x<1
    return 2*x*np.sqrt(a)*quad(lambda t:np.cos(t)**2/np.sqrt(1-x*x*np.sin(t)**4),
                               0,pi/2,epsabs=2e-14,epsrel=2e-14)[0]

def measure(n,rows):
    vals=[A(j*(n-j)) for j in range(n+1)]
    a=1.-1./n**2
    diag=np.zeros(n)
    ev=eigh_tridiagonal(diag,[float(b) for b in vals[1:n]],eigvals_only=True)
    c=corr(n)
    prev=A(n*n)
    s=[]
    for j in range(n//2):
        br,v=one_root(n,vals,ev[n-j-1],(-1)**j,ctx.prec)
        verify(0<br and br<prev,'root ordering')
        prev=br
        y=2*br/(n*n)
        cval=sum(q*w for q,w in zip(c,v))
        verify(cval>A(.5) and cval<1,'fill')
        lt=cval.log()-(1-cval).log()
        verify(lt.rad()<A(2)**-60,'precision')
        B,d=float(y),float(lt)
        p1,p2=action(B,a),action(B)
        s.append([n,j,B,d,p1,p2,d-n*p1,d-n*p2,(d/n-p2)])
    rows.extend(s)
    s=np.array(s)
    j=int(np.argmax(abs(s[:,-1])))
    return [n,s.shape[0],s[0,2],*np.max(abs(s[:,-3:]),axis=0),j,
            s[-1,6],float(abs(s[j,7])/np.log(n)),float(abs(s[j,7])*n)]

def run():
    allrows=[];test=[]
    for n in [2,3,4,7,8,11,16,31,32,64,127,128,256,512,768,1024]:
        t=perf_counter()
        ctx.prec=4*n+150
        m=measure(n,allrows)
        test.append(m)
        print('n, max logit discrepancy, max op discrepancy, rank, seconds',n,round(m[4],9),
              round(m[5],11),m[6],round(perf_counter()-t,2),flush=True)
    report('uniform_all','N rank B logit action_a action raw_a raw diff',allrows)
    report('uniform','N count Bmax max_unscaled_a max_unscaled max_scaled rank err_innermost raw_logN raw_times_N',test)
if __name__=='__main__':run()
