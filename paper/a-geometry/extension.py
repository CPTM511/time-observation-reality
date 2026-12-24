"""Two tests specified in extension-plan.md. Run from any folder.
All observations in the output tables are theoretical/simulated.
"""
from window_test import matrix,measure,correlation,A,ctx,verify
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
import csv,sys


def decimal(x):
    value=x.mid().str(19,radius=False)
    verify(abs(x-A(value))<A('1e-14'),str(x))
    return value


def ball(x):
    return A(x.numerator)/x.denominator


@lru_cache(None)
def limit(z):
    # U(z) for two equal adjacent phases. Analytic bound for the rest at 1/4.
    ctx.prec=150
    a=ball(16*z*z)
    verify(a>0 and a<=1,z)
    p=q=v=A(1)
    u=A(1)
    M=100000 if z==F(1,4)else 450
    for m in range(1,M+1):
        p=p*(2*m-1)/(2*m)
        q=q*((4*m-1)*(4*m-3))/((4*m)*(4*m-2))
        v*=a
        b=q*(A(2)/(2*m+1)**2-p*p/(m+1))
        verify(b>0,m)
        u+=v*b
    tail=v/(3*M*A(6*M).sqrt())
    return u.union(u+tail)


def anchors(L,branch):
    D,x=[(3*L//2,3*L//4),(3*L,3*L//4),(2*L,2*L//3),(2*L,L//2)][branch]
    z=F(x*(L-x),L*L)
    z2=F(x*(D-x),D*D)
    a=limit(z);b=limit(z2)
    theory=b/a-1 if z!=z2 else A(0)
    K1,E1,G1,_,_=measure(L,x,1,3,False)
    K2,E2,G2,_,_=measure(D,x,1,3,False)
    verify(K2>K1 and E1.overlaps(E2),'nesting/energy')
    err=K2*G1/(K1*G2)-1
    def bounds(v):
        mid=v.mid().str(14,radius=False)
        verify(abs(v-A(mid))<A('5e-9'),'tail')
        return mid
    return dict(branch=branch+1,L=L,D=D,x=x,z=str(z),z2=str(z2),
                ratio=decimal(K2/K1),geometry_ratio=decimal(G2/G1),residual=decimal(err),
                first_bias=decimal(K1/G1-1),second_bias=decimal(K2/G2-1),
                asymp_residual=bounds(theory),asymp_first=bounds(a-1),asymp_second=bounds(b-1))


def signcheck(n,r,finite):
    _,_,M=matrix(n)
    ctx.prec=200
    c=correlation(n)
    i=(n-1-r)//2
    j=i+r
    verify(0<i<j<n-1,'phase support')
    def cost(a):
        if finite:return A(1)-(A(a)/2).cos_pi()
        return A(a*a)/2
    def calc(sig):
        v=[0]*n;v[i]=1;v[j]=sig
        e=[cost(v[t]-v[t-1])*c[1]for t in range(1,n)]
        d=A(0)
        for a in range(0,n,2):
            for b in range(1,n,2):
                if v[a]!=v[b]:
                    d-=2*M[a//2,b//2]*c[abs(a-b)]*cost(v[a]-v[b])
        return d,e
    same,e1=calc(1);opp,e2=calc(-1)
    verify(same>0 and opp>0,'relative entropy')
    verify(all(a.overlaps(b) for a,b in zip(e1,e2)),'energy profile')
    pair=A(0)if r%2==0 else (M[i//2,j//2]if i%2==0 else M[j//2,i//2])
    theory=-2*pair*c[r]*cost(2)
    verify((opp-same-theory).contains(0),'contrast')
    return dict(L=n,r=r,i=i,j=j,angle='pi/2' if finite else'quadratic',
                energy=decimal(sum(e1)),cost_same=decimal(same),cost_opposite=decimal(opp),
                difference=decimal(theory),fraction=decimal(opp/same-1),
                h_pair=decimal(pair),correlation=decimal(c[r]))


def write(path,rows):
    with path.open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)


def main(folder):
    path=Path(folder)
    path.mkdir(exist_ok=True,parents=True)
    pairs=[]
    for n in [8,16,24,32,64,96,128,192,256]:
        for r in [2,3,5]:
            for finite in [False,True]:pairs.append(signcheck(n,r,finite))
        print('pairs',n,*(round(float(k['fraction']),10)for k in pairs[-5::2]),flush=True)
    write(path/'pairs.csv',pairs)
    rows=[]
    for branch in range(4):
        for L in ([24,48,72,96,120]if branch!=3 else [16,24,32,48,64,96,128]):
            row=anchors(L,branch);rows.append(row)
            if L<=24 or L>=120:
                print('anchor',branch+1,L,*(row[k]for k in ('residual','asymp_residual','first_bias','asymp_first')),flush=True)
    write(path/'anchors.csv',rows)


if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'reproduction')
