"""Independent finite certificate, diagonalizing C directly. No input spectrum.
Floating eigenvectors and clipped eigenvalues serve only as trial factors.
All residuals, error bounds and inequalities in Arb arithmetic.
"""
from flint import arb as A,arb_mat,ctx
from scipy.linalg import eigh,toeplitz
from math import sqrt
import numpy as np
from pathlib import Path
from csv import writer
ctx.prec=125

def need(p,where):
    if not p:raise ArithmeticError(where)
def h(p):
    if p==0 or p==1:return A(0)
    return -p*p.log()-(1-p)*(1-p).log()
def frobenius(R):
    return sum((a*a for a in R.entries()),A(0)).sqrt()
def audit(n):
    row=[A(1)/2]+[(A(d)/2).sin_pi()/(A.pi()*d) for d in range(1,n)]
    w,v=eigh(toeplitz([float(x)for x in row]),driver='evd')
    d=[A(float(x)) for x in np.clip(w,0,1)]
    C=arb_mat([[row[abs(i-j)] for j in range(n)]for i in range(n)])
    V=arb_mat(v.tolist())
    R=C*V
    for j in range(n):
        for i in range(n):R[i,j]-=V[i,j]*d[j]
    e=frobenius(R)
    b=frobenius(V.transpose()*V-arb_mat(np.eye(n).tolist()))
    need(b<1,n)
    # Include 10^-28 guard even if C is exactly 1/2 and both residuals vanish.
    t=(e+2*b/(1+(1-b).sqrt()))/A(n).sqrt()+A('1e-28')
    need(0<t<A(1)/2,n)
    err=n*h(t)
    S=sum(h(u) for u in d)
    return (S-err).union(S+err),e,b,err

def main():
    F=Path(__file__).parent/'results'
    s=[A(0)]
    with (F/'direct.tsv').open('w',encoding='utf-8',newline='')as fp:
        w=writer(fp,delimiter='\t',lineterminator='\n')
        w.writerow(['N','S','e_F','b_F','error_bound'])
        for n in range(1,257):
            values=audit(n)
            s.append(values[0])
            w.writerow([n]+[x.str(18) for x in values])
            if n%64==0:print(n,values[-1].str(8),flush=True)
    need(all(s[i+1]>s[i] for i in range(256)),'growth')
    need(all(2*s[i]>s[i-1]+s[i+1]for i in range(1,256)),'concave')
    # Alternate constant absorbs a small part of the error in the leading term.
    c=A('77.976056368')
    floor=A('0.1')
    f=[A(0)]+[(t*6).exp()/c for t in s[1:]]
    r=[A(0)]+[abs(f[j]-j*j+floor)for j in range(1,257)]
    # Maximum absolute residual sum over all admissible one-sided choices,
    # via a weighted independent set on distances separated by >=4.
    q=[A(0)]*4
    for j in range(4,257):q.append(q[-1].max(q[-4]+r[j]))
    g=2*q[-1]
    need(g<floor,'dimension lower bound')
    print('two-sided upper bound',g.upper().str(14))
    # Only now compare to the tridiagonal certificate.
    rows=(F/'block.tsv').read_text().splitlines()
    need(len(rows)==256,'file length')
    for n,row in enumerate(rows,1):
        k,v=row.split('\t')
        need(n==int(k) and s[n].overlaps(A(v)),n)
    print('overlap',len(rows))
if __name__=='__main__':main()
