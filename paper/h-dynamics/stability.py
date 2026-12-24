"""Direct optimization of relative-entropy differences.
The Hungarian assignment on diagonal inputs is exact over all unitaries:
the objective is linear on the squared moduli, all permutations are attainable.
"""
from test_orbit import *
from scipy.optimize import linear_sum_assignment
import math
from itertools import permutations

def delta_matrix(p,q):
    def m(p):
        lp=np.log(p)
        return p[:,None]*(lp[:,None]-lp[None,:])
    return m(p)-m(q)

def endpoints(p,q):
    dm=delta_matrix(p,q)
    def best(maximise):
        return math.fsum(dm[linear_sum_assignment(dm,maximize=maximise)])
    return best(False),best(True)

def exactbinary():
    rows=[]
    for d in list(range(2,17))+[25,40]:
        for r in sorted(set([1,d//2,max(1,d//3),max(1,d//4),min(d//2,d//3+1)])):
            s=d-r
            for alpha in (.001,.09,.5,.95):
                x=r/d
                y=s/d
                # Limit first bias for large s/r to keep the negative branch away from singularity
                z=alpha/s
                v=np.array([(1+s*z)/d,(1-r*z)/d])
                alt=solve2(weights(v),[r,s])[0]
                w=alt[1]-alt[0]
                J=weights(v)[0,1]
                p=np.repeat(v,[r,s]); q=np.repeat(alt,[r,s])
                D=np.abs(p-q).sum()/2
                Gamma=np.ptp(np.log(p/q))
                M=r*J
                lo,hi=endpoints(np.kron(p,p),np.kron(q,q))
                eta=max(-lo,hi)
                theory=M*D*min(2,s/r)
                targethi=J*(z+w)*r*r*(2*y-x)
                ed=max(abs(-lo-theory),abs(hi-targethi))
                est=max(abs(lo),abs(hi),1.e-20)
                assert ed<1.e-12 and ed/est<.0001,(d,r,alpha,ed,est)
                rows.append([d,r,s,alpha,z,w,D,Gamma,M,lo,hi,theory,ed,ed/est,eta/(M*D),
                             Gamma*(-np.expm1(-Gamma/2))**2/(eta*d*d)])
    report('assignment','d r s sdelta positive_delta w D Gamma M min_delta max_delta eta_theory abs_error rel_error eta_over_MD gamma_normalized',rows)
    print('errors:',max(x[-4] for x in rows),max(x[-3] for x in rows))

def reference():
    rows=[]
    for a in (.001,.03,.2,.4,.8,.99):
        for b in (0,.001,.02,.1,.5,.9,.99):
            u=np.array([1+a,1-a])/2
            t=np.array([1+b,1-b])/2
            P=np.kron(u,t)
            Q=np.kron(u[::-1],t)
            m=delta_matrix(P,Q)
            vals=[math.fsum(m[np.arange(4),v]) for v in permutations(range(4))]
            gap=max(map(abs,vals))
            swap=m[np.arange(4),[0,2,1,3]].sum()
            opt=2*(np.arctanh(a)*b+a*np.arctanh(b))
            assert abs(opt-gap)<2e-14 and abs(swap+gap)<2e-14
            rows.append([a,b,gap,swap,opt,abs(opt-gap)])
    report('reference','a b max_abs swap theory abs_error',rows)

def longscale():
    import mpmath as mp
    mp.mp.dps=100
    rows=[]
    for d in [3,10,100,1000,10000,1000000,10**10]:
        for val in ['.99','.2','.01','1e-4','1e-8','1e-15']:
            t=mp.mpf(val)
            y=mp.mpf(d-1)/d
            x=1-y
            L=mp.log1p(y*t)-mp.log1p(-x*t)
            def f(a):return a*(mp.log1p(x*a)-mp.log1p(-y*a))-t*L
            low=mp.mpf(0);high=mp.mpf(1)
            for _ in range(300):
                mid=(low+high)/2
                if f(mid)>0:high=mid
                else:low=mid
            w=(high+low)/2
            assert abs(f(w))<mp.mpf('1e-75')
            G=L+mp.log1p(x*w)-mp.log1p(-y*w)
            eta=2*y*t*L*(t+w)/(d*d)
            rows.append([d,val,*map(float,[G,eta,G/(2*t),eta*d*d/(4*y*t**3),G**3/(d*d*eta)])])
    report('rare','d z Gamma eta Gamma_over_2z scaled_eta Gamma3_over_d2eta',rows)

if __name__=='__main__':
    exactbinary()
    reference()
    longscale()
