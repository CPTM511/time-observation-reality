"""Interval arithmetic for the infinite half-filled nearest-neighbour chain.
All array indices are zero based. Interior lattice bonds are numbered 1,...,N-1.
Python 3.12, python-flint 0.8.0, scipy 1.16.3. SciPy supplies root guesses only.
"""
from flint import arb as A,arb_mat,ctx
from scipy.linalg import eigh_tridiagonal
from time import perf_counter
import sys


def verify(x,msg):
    if not x: raise ArithmeticError(str(msg))


def correlation(n):
    p=1/A.pi()
    return [A(1)/2]+[A(0) if j%2==0 else p*((-1)**(j//2))/j for j in range(1,n)]


def one_root(n,vals,mu,sgn,bits):
    m=n//2
    # Jacobi three-term recurrence and its derivative in the spectral variable.
    def residual(x,collect=False):
        row=[A(1)] if collect else None
        u,v=A(0),A(1)
        a,b=A(0),A(0)
        for i in range(m):
            u,v=v,(x*v-vals[i]*u)/vals[i+1]
            a,b=b,(u+x*b-vals[i]*a)/vals[i+1]
            if collect:row.append(v)
        if n%2==0:
            f,df=v-sgn*u,b-sgn*a
        elif sgn==1:
            f,df=x*v-2*vals[m]*u,v+x*b-2*vals[m]*a
        else:
            f,df=v,b
        return (f,df,row)
    x=A(float(mu))
    for i in range(bits.bit_length()+2):
        f,d,_=residual(x)
        if d.contains(0):raise ArithmeticError('root derivative')
        nxt=(x-f/d).mid()
        if x==nxt:break
        x=nxt
    # The accepted roots rely on signs on disjoint real intervals, not convergence.
    for margin in range(36,bits//2,24):
        eps=A(2)**(-bits+margin)
        l=x-eps;h=x+eps
        a=residual(l)[0];b=residual(h)[0]
        if a*b<0:break
    else:raise ArithmeticError(('no bracket',n,mu))
    interval=l.union(h)
    row=residual(interval,True)[2]
    if n%2 and sgn==-1: row[m]=A(0)
    vec=row[:n-m]+[sgn*u for u in reversed(row[:m])]
    return interval,vec


def solve(n,need_matrix=False,bits=None):
    if n<1: raise ValueError('empty interval')
    if bits is None:bits=4*n+150
    ctx.prec=bits
    vals=[A(i*(n-i))for i in range(n+1)]
    c=correlation(n)
    eig=eigh_tridiagonal([0.]*n,[float(a) for a in vals[1:n]],eigvals_only=True)
    entropy=A(2).log()if n%2 else A(0)
    last=A(n*n+1);gap=A(1);roots=[]
    for j in range(n//2):
        interval,v=one_root(n,vals,eig[-1-j],(-1)**j,bits)
        verify(0<interval and interval<last,('disjointness',n,j))
        last=interval
        # C and T commute; the first coordinate of v is exactly one.
        p=sum(a*b for a,b in zip(c,v))
        q=1-p
        verify(0<p<1 and 0<q<1,('spectrum precision',n,j,str(p)[:45]))
        entropy-=2*(p*p.log()+q*q.log())
        gap=gap.min(p).min(q)
        if need_matrix:
            norm=sum(u*u for u in v)
            roots.append((v,2*(q.log()-p.log())/norm))
    verify(entropy.rel_accuracy_bits()>75,('entropy precision',n,entropy.rel_accuracy_bits()))
    # Spectrum symmetric about zero by alternating site signs. If n odd the middle
    # vector is also invariant up to sign under that transformation, giving p=1/2.
    if not need_matrix:return entropy
    verify(n>=2 and len(roots)>0,'matrix requires at least two sites')
    X=arb_mat([[u for u in v[::2]] for v,w in roots])
    Y=arb_mat([[u*w for u in v[1::2]] for v,w in roots])
    M=X.transpose()*Y
    verify(all(x.rad()<A(2)**-70 for x in M.entries()),('matrix precision',n))
    return entropy,gap,M


if __name__=='__main__':
    for a in sys.argv[1:] or ('8','16','32','64','128','256'):
        t=perf_counter()
        n=int(a)
        S,gap,M=solve(n,True)
        print(n,S.str(14),gap.str(6),M[n//4,n//4].str(10),S.rel_accuracy_bits(),round(perf_counter()-t,3),flush=True)
