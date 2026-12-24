"""Integer-only certificates for synchronized orthogonal qutrits.
Only the displayed 'diagnostic' value and the input cross-check use floats."""
from math import isqrt
import csv
from fractions import Fraction
from atomic import out,write

def bound(D,N,k=182):
    # A_n and B_n are coefficients of (1+x+2x^D)^N and (1+x-2x^D)^N.
    assert D>=2
    K=1<<k
    A=[1]+[0]*(D-1);B=A.copy()
    a=b=1
    total=1
    lo=hi=K//2
    shift=2*N+1
    for n in range(1,N*D+1):
        r=n%D
        u=N+1-n
        v=2*(D*(N+1)-n)
        a,ea=divmod(u*a+v*A[r],n)
        b,eb=divmod(u*b-v*B[r],n)
        assert not ea and not eb and -a<=b<=a
        A[r]=a;B[r]=b
        total+=a
        if a==b or a==-b:continue
        if shift>=k:
            x=(a+b)>>(shift-k)
            y=(a-b)>>(shift-k)
        else:
            x=(a+b)<<(k-shift)
            y=(a-b)<<(k-shift)
        lo+=isqrt(x*y)
        hi+=1+isqrt((x+1)*(y+1))
    assert total==1<<(2*N)
    assert a==1<<N and b==(-2)**N
    return lo,hi,k

def run():
    with open(out/'copy_thresholds.csv',encoding='utf8') as f:data=list(csv.DictReader(f))
    rows=[]
    for row in data:
        D,N,t=int(row['D']),int(row['first_N']),Fraction(row['success'])
        for n in [N-1,N]:
            lo,hi,k=bound(D,n)
            if n==N:
                assert lo*t.denominator>=t.numerator*(1<<k)
            else:assert hi*t.denominator<t.numerator*(1<<k)
            diag=(lo+hi)/(1<<(k+1))
            assert abs(diag-float(row['actual' if N==n else 'previous']))<1e-10
            rows.append([D,str(t),n,lo,hi,k,diag,(hi-lo)/(1<<k)])
        print(D,t,N,round(rows[-2][-2],11),round(rows[-1][-2],11),flush=True)
    write('integer_checks','D target N numerator_lo numerator_hi k diagnostic width',rows)
if __name__=='__main__':run()
