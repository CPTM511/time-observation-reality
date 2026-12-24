"""A direct many-body cross-check of the sign-flip experiment in pairs.csv.
Does not form the single-particle modular operator or use commutation with T.
Builds the 256-state density matrix in the occupation basis, block by block.
"""
from itertools import combinations
from mpmath import mp as m
from pathlib import Path
import csv,sys

m.dps=62
n=8
tol=m.mpf('1e-32')


def check(cond):
    if not cond:raise ArithmeticError('many-body cross-check failed')


def sectors():
    C=m.matrix(n)
    for i in range(n):
        for j in range(n):
            C[i,j]=(m.mpf('.5') if i==j else m.sinpi(m.mpf(i-j)/2)/(m.pi*(i-j)))
    den=m.eye(n)-C
    vacuum=m.det(den)
    R=C*den**-1
    for p in range(n+1):
        basis=list(combinations(range(n),p));d=len(basis)
        rho=m.matrix(d)
        for i,s in enumerate(basis):
            for j in range(i+1):
                t=basis[j]
                value=m.det(m.matrix([[R[a,b]for b in t] for a in s])) if p else 1
                rho[i,j]=rho[j,i]=vacuum*value
        lambdas,V=m.eigsy(rho)
        check(min(lambdas)>0)
        log=V*m.diag([m.log(x) for x in lambdas])*V.T
        yield basis,rho,log


def main(directory):
    rows=list(csv.DictReader((Path(directory)/'pairs.csv').open()))
    keys=[(r,sign,finite)for r in [2,3,5]for sign in [1,-1]for finite in [True,False]]
    values={k:m.mpf(0)for k in keys}
    energies={k:[m.mpf(0)]*(n-1)for k in keys}
    trace=m.mpf(0)
    for basis,rho,log in sectors():
        d=len(basis)
        trace+=sum(rho[t,t] for t in range(d))
        for r,sign,finite in keys:
            key=(r,sign,finite)
            a=(n-1-r)//2;b=a+r
            phi=[int(a in occ)+sign*int(b in occ)for occ in basis]
            for t in range(d):
                for u in range(t):
                    z=phi[t]-phi[u]
                    if z==0:continue
                    # Tr[(U rho U* - rho) log(rho)] with the minus sign in D.
                    loss=(1-m.cospi(m.mpf(z)/2)) if finite else m.mpf(z*z)/2
                    part=rho[t,u]*loss
                    values[key]+=2*part*log[t,u]
                    delta=set(basis[t])^set(basis[u])
                    if len(delta)==2 and max(delta)-min(delta)==1:
                        # Adjacent fermion hopping matrix element -1/2, twice.
                        energies[key][min(delta)]+=part
    check(abs(trace-1)<tol)
    discrepancies=[]
    for key in keys:
        r,sign,finite=key
        row=next(row for row in rows if int(row['L'])==n and int(row['r'])==r and
                 (row['angle']=='pi/2')==finite)
        discrepancies.extend([abs(values[key]-m.mpf(row['cost_same' if sign>0 else 'cost_opposite'])),
                              abs(sum(energies[key])-m.mpf(row['energy']))])
        check(all(abs(i-j)<tol for i,j in zip(energies[key],energies[(r,-sign,finite)])))
    check(max(discrepancies)<m.mpf('1e-15') and len(discrepancies)==24)
    for r in (2,3,5):
        print('L=8 r=',r,'full finite-angle D(opp)-D(same) =',
              m.nstr(values[r,-1,True]-values[r,1,True],17))
    print('checked',len(discrepancies),'entries, max absolute error =',m.nstr(max(discrepancies),6))


if __name__=='__main__':main(sys.argv[1]if len(sys.argv)>1 else 'reproduction')
