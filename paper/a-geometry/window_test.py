"""Independent interval-entropy and perturbation calculations in the fermion chain.
Run in a clean output directory. Never treat the generated CSV as measured data.
"""
from spectrum import A,ctx,correlation,solve,verify
from pathlib import Path
import csv,sys
from functools import lru_cache

lengths=(16,24,32,48,64,96,128)


@lru_cache(maxsize=None)
def matrix(n):
    return solve(n,True)


@lru_cache(maxsize=None)
def entropy(n):
    return solve(n)


def pulse(n,x,w,m,finite):
    ctx.prec=256
    verify(w<x and x+w<n,'pulse touches exterior')
    v=[]
    for i in range(n):
        a=1-A((2*i+1-2*x)**2)/(4*w*w)
        v.append(a**m if a>0 else A(0))
    if finite:
        def change(z):return 1-(A.pi()*z/2).cos()
    else:
        def change(z):return z*z/2
    e=[change(v[i]-v[i-1])/A.pi() for i in range(1,n)]
    return v,change,[(j+1,a)for j,a in enumerate(e)if a>0]


def prediction(n,x,w,m,finite):
    # The static side sees the probe's energy profile and interval entropies only.
    # It has no access to the modular hopping matrix.
    energies=pulse(n,x,w,m,finite)[2]
    entries=[(a,entropy(j),entropy(n-j))for j,a in energies]
    S=entropy(n)
    ctx.prec=256
    weighted=sum(a*((u+v-S)*3).exp()for a,u,v in entries)
    return weighted


def measure(n,x,w,m,finite):
    # Independent side uses C and the single-particle logarithm of the restricted
    # state. No interval entropy appears in the response.
    _,gap,M=matrix(n)
    ctx.prec=256
    v,change,energies=pulse(n,x,w,m,finite)
    c=correlation(n)
    cost=A(0)
    for i in range(0,n,2):
        for j in range(1,n,2):
            if abs(i+A(1)/2-x)>=w and abs(j+A(1)/2-x)>=w:continue
            cost-=2*M[i//2,j//2]*c[abs(i-j)]*change(v[i]-v[j])
    E=sum(a for j,a in energies)
    ideal=2*A.pi()*sum(a*j*(n-j)/n for j,a in energies)
    var=sum(a*(j-x)**2 for j,a in energies)/E
    verify((ideal/(2*A.pi()*E)-(x*(n-x)-var)/n).contains(0),'width term')
    verify(cost>0 and ideal>0 and E>0,'pulse')
    return cost,E,ideal,var,gap


def run(L,holdout,narrow,finite):
    D,x,m=(3*L//2,L//4,2) if holdout else (2*L,L//2,3)
    w=1 if narrow else L//8
    args=(x,w,m,finite)
    B1=prediction(L,*args); B2=prediction(D,*args)
    K1,E,G1,var,gap1=measure(L,*args)
    K2,E2,G2,var2,gap2=measure(D,*args)
    verify(K2>=K1 and E.overlaps(E2) and var.overlaps(var2),'nesting/support')
    CMI=entropy(L)+entropy(D-x)-entropy(L-x)-entropy(D)
    ctx.prec=256
    RS=B2/B1; RK=K2/K1; RG=G2/G1
    results=dict(energy=E,variance=var,first_cost=K1,second_cost=K2,
                 entropy_ratio=RS,measured_ratio=RK,geometry_ratio=RG,
                 residual=RK/RS-1,geometry_error=RK/RG-1,static_error=RS/RG-1,
                 first_response_error=K1/G1-1,second_response_error=K2/G2-1,
                 cmi=CMI,point_ratio=(3*CMI).exp(),point_error=RK/((3*CMI).exp())-1,
                 first_time=K1/(2*A.pi()*E),second_time=K2/(2*A.pi()*E))
    verify(all(a.rad()<A(10)**-17 for a in results.values()),('precision',L,[(k,float(a.rad()))for k,a in results.items()if a.rad()>=A(10)**-17]))
    def clean(a):
        # Round the center for portability and verify the full ball fits.
        value=a.mid().str(19,radius=False)
        verify(abs(a-A(value))<A('1e-15'),'serialization')
        return value
    return dict(series='alternate'if holdout else'primary',L=L,D=D,x=x,w=w,m=m,
                pulse='sharp'if narrow else'smooth',angle='pi/2' if finite else'quadratic',
                **{k:clean(v)for k,v in results.items()},edge_gap=gap2.mid().str(7,radius=False))


def main(folder):
    path=Path(folder)
    path.mkdir(exist_ok=True,parents=True)
    rows=[]
    for n in lengths:
        for h in [False,True]:
            for k in [True,False]:
                for f in [False,True]:
                    row=run(n,h,k,f)
                    rows.append(row)
                    if not h and not f:
                        print(n,row['pulse'],*(round(float(row[key]),8) for key in (
                            'entropy_ratio','measured_ratio','residual','first_response_error')),flush=True)
    with (path/'predictions.csv').open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)
    print('Rows',len(rows),'sizes',entropy.cache_info().misses,matrix.cache_info().misses)


if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'reproduction')
