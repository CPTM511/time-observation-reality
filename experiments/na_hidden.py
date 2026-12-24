"""Construct a seven-line positive jump spectrum hidden by linear losses at four flight times.
No experimental data or archived scripts used. Frequency is wave number times 10 nm.
"""
from na_model import massradius,L,d,xi0,mm,const,emit
import numpy as np
from scipy.special import sici,spherical_jn
from scipy.optimize import linprog
from flint import arb as R,arb_mat,ctx
ctx.prec=154
M=np.array([145.,170.,195.])
times=np.arange(4,8)/4
def rank(q):
    r=massradius(M)/1.e-8
    z=r[:,None]*q
    W=(3*spherical_jn(1,z)/z)**2
    y=d*xi0(M,158.)/1.e-8
    x=y[:,None,None]*times[None,:,None]*q
    A=(M/170.)[:,None,None]**2*W[:,None,:]*times[None,:,None]*(1-sici(x)[0]/x)
    return np.vstack((np.ones(len(q)),np.diff(A,2,axis=1).reshape(6,-1)))
def search():
    k=np.arange(2,121,dtype=int)
    U=rank(k/20.)
    scale=np.max(abs(U),axis=1)
    R0=U/scale[:,None]
    obj=k
    res=linprog(obj,A_eq=R0,b_eq=np.eye(7)[0],bounds=(0,None))
    assert res.success
    s=k[res.x>1.e-8]
    assert len(s)==7
    return s.tolist()
def verify(line):
    assert len(set(line))==len(line)==7
    q=[R(int(a))/20 for a in line]
    pi=R.pi();u=R('1.66053906892e-24')
    def f(m,t):
        m=R(m)
        rho=(3*m*u/(4*pi*971)).root(3)*R(10)**8
        y=R('6.62607015e-34')*R('.98375')/(m*u*R('133e-9')*158)*R(10)**8
        def weight(w):
            a=w*rho
            return 9*((a.sin()-a*a.cos())/a**3)**2
        return [(m/170)**2*t*weight(w)*(1-(w*y*t).si()/(w*y*t)) for w in q]
    rows=[ [R(1) for z in line] ]
    T=[R(i)/4 for i in range(4,8)]
    logs=[]
    for mass in (145,170,195):
        sub=[f(mass,t) for t in T]
        for j in [0,1]:
            rows.append([a-2*b+c for a,b,c in zip(*sub[j:j+3])])
        logs.append(sub)
    A=arb_mat(rows)
    det=A.det()
    assert not det.contains(0)
    W=A.solve(arb_mat([[1]]+[[0]for _ in range(6)]))
    assert all(W[i,0]>0 for i in range(7))
    chk=A*W
    assert chk[0,0].contains(1) and all(chk[i,0].contains(0) for i in range(1,7))
    out=[]
    for mass,sub in zip([145,170,195],logs):
        b=arb_mat(sub)*W
        slope=4*(b[1,0]-b[0,0])
        base=b[0,0]-slope
        assert all((b[i,0]-slope*t-base).contains(0) for i,t in enumerate(T))
        early=R(1)/8
        diff=(arb_mat([f(mass,early)])*W)[0,0]-slope*early-base
        assert not diff.contains(0)
        out.append(dict(mass=mass,intercept=str(base),slope=str(slope),early=str(diff)))
    return dict(lines=line,step='.05',mix=[str(W[i,0]) for i in range(7)],det=str(det),parameters=out)
if __name__=='__main__':emit(verify(search()))
