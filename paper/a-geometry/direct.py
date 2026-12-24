"""Small systems, second calculation using mpmath dense diagonalization only.
Reads predictions.csv only after making predictions. No tridiagonal matrix used.
Usage: python direct.py path/to/predictions.csv
"""
from mpmath import mp as m
from functools import lru_cache
import csv,sys
m.dps=105


@lru_cache(None)
def system(n):
    I=m.eye(n)
    C=m.matrix(n)
    for i in range(n):
        for j in range(n):
            C[i,j]=m.mpf('.5') if i==j else m.sinpi(m.mpf(i-j)/2)/(m.pi*(i-j))
    p,U=m.eigsy(C)
    if min(p)<=0 or max(p)>=1:raise ArithmeticError('increase precision')
    S=-sum(z*m.log(z)+(1-z)*m.log(1-z)for z in p)
    if n not in (16,24,32,36,48,64):return S,None,None
    K=U*m.diag([m.log(1/t-1)for t in p])*U.T
    return S,C,K


def branch(n,x,w,k,finite):
    S,C,K=system(n)
    V=m.matrix([max(m.mpf(0),1-((m.mpf(i)+m.mpf('.5')-x)/w)**2)**k for i in range(n)])
    if finite:
        ph=m.diag([m.expjpi(v/2) for v in V])
        change=ph*C*ph.H-C
    else:
        v=m.diag(V)
        comm=v*C-C*v
        change=-(v*comm-comm*v)/2
    d=m.re(sum(K[i,j]*change[j,i] for i in range(n)for j in range(n)))
    Q=m.mpf(0);E=m.mpf(0)
    for j in range(1,n):
        cost=-m.re(change[j-1,j])
        if abs(cost)<m.mpf('1e-80'):continue
        Q+=cost*m.exp(3*(system(j)[0]+system(n-j)[0]-S))
        E+=cost
    return d,E,Q


def calculate():
    checks={}
    for n in [16,24,32]:
        for alt in [False,True]:
            x,k,d=(n//4,2,n*3//2)if alt else (n//2,3,2*n)
            for width in [1,n//8]:
                for finite in [False,True]:
                    args=(x,width,k,finite)
                    A,E,P=branch(n,*args);B,E2,Q=branch(d,*args)
                    if abs(E-E2)>m.mpf('1e-75'):raise ArithmeticError('energy')
                    checks[(n,d,width,finite)]=[E,A,B,Q/P,B/A,B*P/(A*Q)-1]
        print('Dense check finished through base length',n,flush=True)
    return checks


def main():
    checks=calculate()
    labels=['energy','first_cost','second_cost','entropy_ratio','measured_ratio','residual']
    errors=[]
    for row in csv.DictReader(open(sys.argv[1],encoding='utf-8')):
        key=(int(row['L']),int(row['D']),int(row['w']),row['angle']=='pi/2')
        if key not in checks:continue
        vals=checks.pop(key)
        errors.extend(abs(val-m.mpf(row[k]))for k,val in zip(labels,vals))
    if len(errors)!=144 or checks or max(errors)>=m.mpf('1e-15'):
        raise ArithmeticError(('disagreement',len(errors),max(errors)))
    print('Verified',len(errors),'entries; maximum absolute difference',m.nstr(max(errors),6))


if __name__=='__main__':main()
