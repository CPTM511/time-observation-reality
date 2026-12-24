"""Upper and lower certificates without enumerating all discrete facets.
Candidate search uses doubles; final signs use outward-rounded Arb balls.
"""
from extension import *
from scipy.linalg import eigh,solve_triangular
from scipy.optimize import brentq
from flint import arb,arb_mat,ctx
from functools import lru_cache
ctx.prec=128

def spec(N,k,paired):
    l=k//2
    if not paired:return [(N,l,0,0)]
    return [(N-b-c,(k-b-c)//2,b,c)for b,c in [(0,0),(1,0),(0,1),(1,1)]if k>=b+c and (k-b-c)%2==0]

def basis(n,m,a,paired):
    # Normalized orthogonal polynomial transition and symmetric shift
    T=np.eye(m+1);T[np.diag_indices(m+1)]=(1-a*a)**(.5*np.arange(m+1))
    W=np.eye(m+1)
    i=np.arange(m+1)
    for t in range(1,m+1):
        j=i[t:]
        h=i[:-t]
        T[h,j]=T[h,j-1]*a*np.sqrt(j*(n-j+1))/t
        if paired:
            L=np.sqrt(j/(n-j+1))
            if t==1:W[h,j]=-L/np.sqrt(1-a*a)
            else:W[h,j]=-W[h,j-1]*np.sqrt((1-a)/(1+a))*L
            W[j,h]=W[h,j]
    return T,W

@lru_cache(None)
def fair(n,m,paired):return basis(n,m,0.,paired)[1]

def gram(n,m,b,c,a,paired):
    T,W=basis(n,m,a,paired)
    return 2*fair(n,m,paired)-(1+a)**b*(1-a)**c*(T.T@W@T)

def mineig(N,k,a,paired):
    return min(eigh(gram(*sp,a,paired),subset_by_index=[0,0],eigvals_only=True)[0] for sp in spec(N,k,paired))

def estimate(N,k,paired):
    return brentq(lambda a:mineig(N,k,a,paired),0,min(.9,3/sqrt(k*(2*N-k))),xtol=1e-14)

def balls(n,m,a,paired):
    # Independent construction by one-step multipliers at fixed column, in real balls
    T=arb_mat(m+1,m+1); W=arb_mat(m+1,m+1)
    root=(1-a*a).sqrt()
    s=(1-a)/root
    shift=[(arb(j)/(n-j+1)).sqrt() for j in range(m+1)]
    slope=[arb(j*(n-j+1)).sqrt() for j in range(m+1)]
    for j in range(m+1):
        T[j,j]=root**j
        W[j,j]=1
        h=arb(1)
        r=-1/root
        for i in range(j-1,-1,-1):
            h=h*a*slope[i+1]/(j-i)
            T[i,j]=h*T[i,i]
            if paired:
                W[i,j]=W[j,i]=r*shift[i+1]
                r=-s*W[i,j]
    return T,W

def exact_sign(sp,num,den,paired):
    n,m,b,c=sp
    a=arb(num)/den
    T,W=balls(n,m,a,paired)
    _,I=balls(n,m,arb(0),paired)
    B=I*2-(T.transpose()*W*T)*((1+a)**b*(1-a)**c)
    g=gram(*sp,num/den,paired)
    def arr(x):return arb_mat(x.tolist())
    if paired:
        # Prove positive definiteness by strict row dominance of a congruence
        u=solve_triangular(np.linalg.cholesky(g),np.eye(m+1),lower=True)
        C=arr(u)
        Z=C*B*C.transpose()
        vals=[Z[i,i]-sum(abs(Z[i,j]) for j in range(m+1) if i!=j) for i in range(m+1)]
        assert all(x>0 for x in vals)
        return min(float(x.lower()) for x in vals)
    else:
        x=arr(eigh(g,subset_by_index=[0,0])[1])
        y=(x.transpose()*B*x)[0,0]
        assert y<0
        return float(y.upper())

def certify(N,k):
    den=2**34
    lo=int(estimate(N,k,True)*den)-2
    hi=int(estimate(N,k,False)*den)+3
    assert 0<lo<hi<den
    signs=[exact_sign(s,lo,den,True) for s in spec(N,k,True)]
    neg=exact_sign(spec(N,k,False)[0],hi,den,False)
    fac=sqrt(k*(2*N-k))/log(2)
    return [N,k,lo,hi,den,*[format(t,'.10g') for t in (lo/den,hi/den,lo*fac/den,hi*fac/den)],
            format(min(signs),'.3g'),format(neg,'.3g')]

def tests():
    # direct scalar products under the binomial, including x=0 shifted to -1
    from math import factorial
    def polys(x,n,m):
        def choose(x,j):
            return prod(x-i for i in range(j))/factorial(j)
        return np.array([sum(choose(x,r)*choose(n-x,j-r)*(-1)**(j-r) for r in range(j+1))
                         /sqrt(comb(n,j)) for j in range(m+1)])
    errors=[]
    for n in range(2,14):
        for m in range(1,n//2+1):
            for a in (0,.02,.1,.4):
                p=(1+a)/2
                for shift in [False,True]:
                    A=sum(comb(n,x)*p**x*(1-p)**(n-x)*np.outer(polys(x,n,m),polys(x-int(shift),n,m))
                          for x in range(n+1))
                    T,W=basis(n,m,a,shift)
                    err=np.max(abs((A+A.T)/2 - T.T@W@T))
                    assert err<1e-10,(n,m,a,err)
                    errors.append(err)
    print('binomial Gram checks',len(errors),max(errors),flush=True)

def run():
    tests()
    rows=[]
    for N in (12,20,40,128,256,512,4096,10**6):
        for k in sorted(set([2,3,4,8,16,32,64,128,192,N//4,N//2,3*N//4,N-1])):
            if 2<=k<N and k<=192:
                r=certify(N,k)
                rows.append(r)
        print('done',N,len(rows),rows[-1][1:9],flush=True)
    save('gram.csv','N k low high den lower upper norm_lo norm_hi scaled_row_margin neg_ball_upper',rows)

if __name__=='__main__':run()
