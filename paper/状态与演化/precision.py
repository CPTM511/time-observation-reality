"""Exact finite lower and upper distances for t/sqrt(N) at k=2r.
Floating point is used only to suggest a tiny discrete support. All inequalities
are re-evaluated with rational arithmetic, including the moment constraints.
"""
from extension import *
from itertools import product
from math import isqrt

def unit_factor(j):
    """E |sum of j fair signs| / 2."""
    return F(sum(comb(j,x)*abs(j-2*x) for x in range(j+1)),2**(j+1))

def coeffs(N,k):
    # Basis of the normalized distinct-index spins B_i.
    # N=None denotes the Hermite limit.
    out=[[F(1)]+[F(0)]*k]
    for j in range(k):
        new=[F(0)]*(k+1)
        for i in range(j+1):
            new[i+1]+=out[-1][i]*(1-(F(i,N) if N else 0))
            if i:new[i-1]+=out[-1][i]*i
        out.append(new)
    return out

def lin(A,b,positive=False):
    n=len(A)
    v=[list(a)+[d] for a,d in zip(A,b)]
    for i in range(n):
        if positive:assert v[i][i]>0
        x=v[i][i]
        assert x!=0
        v[i]=[t/x for t in v[i]]
        for l in range(n):
            if l!=i:
                v[l]=[a-v[l][i]*q for a,q in zip(v[l],v[i])]
    return [a[-1]for a in v]

def extremal(N,r,t):
    k=2*r
    matrix=coeffs(N,k)
    target=[F(1)]+[-t**j for j in range(1,k+1)]
    moments=[dot(row,target)for row in matrix]
    A=[[moments[i+j]for i in range(r)]for j in range(r)]
    g=lin(A,[-z for z in moments[r:2*r]],True)+[F(1)]
    sq=[F(0)]*(k+1)
    for i in range(r+1):
        for j in range(r+1):sq[i+j]+=g[i]*g[j]
    coeff=[dot(v,sq)for v in zip(*matrix)]
    deficit=-dot(coeff,target)
    assert deficit>0
    return g,coeff,deficit,moments

def prove(L,r,t):
    k=2*r
    N=L*L
    g,c,q,mu=extremal(N,r,t)
    _,_,qi,_=extremal(None,r,t)
    factor=unit_factor(k)
    value=qi*factor
    low=q/sum(abs(c[j])*L**j/unit_factor(j)for j in range(1,k+1))
    # Locate possible support pairs approximately, then use pure rationals.
    z=np.roots(list(map(float,g[::-1])))
    assert max(abs(z.imag))<1.e-6
    base=[(N+int(np.floor(L*a)))//2 for a in sorted(z.real)]
    for delta in product([0,1,-1,2,-2],repeat=r):
        xs=[x+j+t0 for x,t0 in zip(base,delta) for j in (0,1)]
        if xs!=sorted(set(xs)) or min(xs)<0 or max(xs)>N:continue
        ys=[F(2*x-N,L) for x in xs]
        A=[[v**j for v in ys]for j in range(k)]
        prob=lin(A,mu[:k])
        if min(prob)>=0:break
    else:raise ValueError((L,r,t,base))
    assert sum(prob)==1
    for j in range(k):
        assert sum(p*y**j for y,p in zip(ys,prob))==mu[j]
    err=(sum(p*y**k for y,p in zip(ys,prob))-mu[k])/(L**k*c[k])
    # Direct hypergeometric check of every k-string
    a=t/L
    p=(1+a)/2
    for j in range(k+1):
        test=sum(m*comb(x,j)*comb(N-x,k-j) for x,m in zip(xs,prob))/(comb(N,k)*comb(k,j))
        diff=test+p**j*(1-p)**(k-j)-2*F(1,2)**k
        assert diff==err*F((-1)**(k-j),2**k)
    high=factor*err
    assert 0<low<=high
    fs=lambda x:format(float(x),'.12g')
    return [N,k,t,value,fs(value),fs(low*N**r),fs(high*N**r),fs(low),fs(high),low,high,
            encode(xs),encode(prob),encode(g)]

def main():
    arr=[]
    for r in range(1,5):
        for L in [50,100,250,1000,10000,1000000]:
            item=prove(L,r,F(1,r))
            arr.append(item)
            if L in [100,1000000]:print(item[:9])
    save('precision.csv','N k t limit limit_decimal scaled_min scaled_max lower upper low_Q high_Q x weights monic',arr)

if __name__=='__main__':main()
