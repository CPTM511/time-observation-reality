"""Independent check by high precision differentiation of distances and quadrature.
No inverses, gradients, or synthetic data imported from the double solver.
"""
from mpmath import mp as m
from itertools import combinations
from math import comb
from pathlib import Path
import csv
m.dps=66
one=m.mpf(1)
def need(cond,where):
    if not cond:raise ArithmeticError(where)
def s(t,z):
    return m.sinh(t*z)/t if t else z
def spectrum_gap(N,sites,F):
    def U(l):
        a,b,c,d=l
        return F(a,b)+F(c,d)-F(a,c)-F(b,d)
    def V(l):
        a,b,c,d=l
        return F(a,d)+F(b,c)-F(a,c)-F(b,d)
    M=[]
    for i in (0,1):
        for T in U,V:
            M.append([m.diff(lambda z:T((sites[:j]+[z]+sites[j+1:])[i:i+4]),t) for j,t in enumerate(sites)])
    A=m.matrix(M)
    x=m.lu_solve(A[:,1:],-A[:,0])
    truth=[N(t)/N(sites[0])for t in sites]
    return max(abs(x[j]/truth[j+1]-1)for j in range(4)),abs(m.det(A[:,1:]))
def one_case(phase,ratio):
    c=m.mpf('1.5')
    r=m.mpf('1.14')
    q=r*ratio
    a,b,h,d,e=sites=list(map(m.mpf,('-1.20','-.23','.65','1.93','2.50')))
    N=lambda l:1/(1+phase*m.cos(l))
    x=lambda l:l+phase*m.sin(l)
    g=lambda l:m.sin(2*l)/19+l/12
    L=lambda i,j:m.sqrt(N(i)*N(j)*s(r,x(j)-x(i))*s(q,x(j)-x(i)))
    S=lambda i,j:c/3*m.log(L(i,j))+g(i)+g(j)
    H=lambda i,j:m.diff(S,(i,j),(1,1))
    K=lambda i,j:L(i,j)**2*H(i,j)*3/c
    W=lambda i,j:-m.diff(lambda t,z:m.log(H(t,z)),(i,j),(1,1))/H(i,j)
    truth=N(a)/N(d)
    ratio_from=lambda F:-m.diff(lambda z:F(a,z),d)/m.diff(lambda z:F(z,d),a)
    e1=abs(ratio_from(K)-truth)
    e2=abs(ratio_from(W)-truth)
    wrong=abs(ratio_from(lambda i,j:m.exp(6*S(i,j)/c)*H(i,j))-truth)
    # Both rates predicted by entropy derivatives for a local pulse.
    G=L(a,h)*L(h,d)/L(a,d)
    A=m.diff(lambda v:m.log(L(a,v)/L(v,d)),h)
    pred=sorted(G*(G*A+w*m.sqrt((G*A)**2-1)) for w in (-1,1))
    actual=sorted(N(h)*s(t,x(h)-x(a))*s(t,x(d)-x(h))/s(t,x(d)-x(a)) for t in (r,q))
    e3=max(abs(u-v)for u,v in zip(pred,actual))
    e4=abs(G**2*A-sum(actual)/2)
    e5,det=spectrum_gap(N,sites,S)
    # Independent quadrature for the returning light ray.
    e6=abs(2*N(a)*m.quad(lambda u:1/N(u),[a,d])-2*N(a)*(x(d)-x(a)))
    # Flux, energy, pressure, static conservation by trace/Ward independently.
    D=lambda t,l,z:m.sqrt(N(l)*N(z))*s(t,x(z)-x(l))
    def Q(t,z):
        return m.diff(lambda y:D(t,a,y),z,2)/D(t,a,z)
    rho=lambda z:c*(Q(r,z)+Q(q,z))/(12*m.pi)
    R=lambda z:-2*m.diff(N,z,2)/N(z)
    P=lambda z:rho(z)+c*R(z)/(24*m.pi)
    e7=abs((P(h)+rho(h))*m.diff(N,h)/N(h)+m.diff(P,h))
    e8=abs(N(h)**2*c*(Q(q,h)-Q(r,h))/(12*m.pi)-c*(q*q-r*r)/(12*m.pi))
    e9=abs(2*m.pi*rho(d)-m.diff(lambda y:c/3*m.log(L(a,y)),d,2)
            -3/c*m.diff(lambda y:c/3*m.log(L(a,y)),d)**2
            -c/12*m.diff(lambda y:m.log(D(q,a,y)/D(r,a,y)),d)**2)
    errors=(e1,e2,e3,e4,e5,e6,e7,e8,e9)
    need(max(errors)<m.mpf('1e-35'),(phase,ratio,max(errors)))
    return [phase,ratio,*errors,wrong,det,K(a,d)-1]
def main():
    rows=[one_case(m.mpf(p),m.mpf(k)) for p in ('-.48','0','.37')
          for k in ('0','.4','.9','.99','.99999','.9999999999')]
    with (Path(__file__).parent/'results'/'high_precision.tsv').open('w',encoding='utf-8',newline='')as out:
        t=csv.writer(out,delimiter='\t',lineterminator='\n')
        t.writerow('phase k red_K red_W pulse avg_pulse five_clock radar pressure flux energy wrong_cutoff_K det K_minus_one'.split())
        for row in rows:t.writerow(m.nstr(v,12)for v in row)
    print(len(rows),m.nstr(max(max(row[2:11])for row in rows),6))
if __name__=='__main__':main()
