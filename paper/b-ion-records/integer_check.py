"""Independently enumerate all 2 x 2 x 2 tables using integer hypergeometric
coefficients in the two strata of the middle bit. No log-gamma or float PMFs.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import comb,isclose,prod,exp,inf
from scipy.io import loadmat
import csv,sys


def check(x,msg):
    if not x:raise ArithmeticError(msg)


def triple(words,start):
    # Start at the most significant bit of a fixed-width 20-bit word.
    return [int(format(int(w),'020b')[start:start+3],2)for w in words]


def exact(data):
    a,b,c,d,e,f,g,h=[data.count(i)for i in range(8)]
    # Conditional on xy and yz margins, a and c are hypergeometric counts
    # at fixed middle label. Fixing xz further fixes a+c.
    ac=a+c
    top=a+b;bot=e+f;left=a+e
    top2=c+d;bot2=g+h;left2=c+g
    lo=max(0,left-bot,ac-top2,ac-left2)
    hi=min(top,left,ac,ac+bot2-left2)
    check(lo<=a<=hi,'bounds')
    v=[]
    for k in range(lo,hi+1):
        u=ac-k
        v.append(comb(top,k)*comb(bot,left-k)*comb(top2,u)*comb(bot2,left2-u))
    return a-lo,v


def merge(data,block=100):
    z=0;v=[1]
    for i in range(0,len(data),block):
        dz,b=exact(data[i:i+block]);z+=dz
        new=[0]*(len(v)+len(b)-1)
        for j,a in enumerate(v):
            for k,c in enumerate(b):new[j+k]+=a*c
        v=new
    return z,v


def two_sided(z,v):
    return min(Q(1),Q(2*min(sum(v[:z+1]),sum(v[z:])),sum(v)))


def invert(z,v,ratio,lower):
    # Check a proposed exact-conditional endpoint without summing tiny probabilities.
    from decimal import Decimal,localcontext
    with localcontext() as c:
        c.prec=42
        x=Decimal(str(ratio)).exp()
        w=[Decimal(n)*(x**i)for i,n in enumerate(v)]
        target=Decimal(1)/Decimal(3888*200)
        return abs(sum(w[z:]if lower else w[:z+1])/sum(w)/target-1)


def main(path,out):
    tests=list(csv.DictReader((Path(out)/'triplets.csv').open()))
    mat=loadmat(Path(path)/'data_20.mat')['data'][0]
    hits=[];pairs=[];mincase=None;kmax=0;used=0
    for r in tests:
        t,b,j=[int(r[k])for k in ('time_index','row','first_bit')]
        x=triple(mat[t][b,1:].tolist(),j)
        check(all(x.count(i)==int(r[f'c{i:03b}'])for i in range(8)),(t,b,j))
        z,v=exact(x)
        p=two_sided(z,v);pb=two_sided(*merge(x))
        check(isclose(float(p),float(r['p']),rel_tol=1e-10),'main')
        check(isclose(float(pb),float(r['block_p']),rel_tol=1e-10),'stratified')
        hits.append(p);pairs.append(pb)
        if mincase is None or p<mincase[0]:mincase=(p,t,b,j)
        for lower,key in [(True,'log_odds_lo'),(False,'log_odds_hi')]:
            ratio=float(r[key])
            if abs(ratio)==inf:
                check((lower and z==0)or(not lower and z==len(v)-1),'boundary')
            else:
                used+=1
                err=invert(z,v,ratio,lower)
                kmax=max(kmax,err)
                check(err<1e-8,'CI')
    M=len(hits);threshold=Q(1,100*M)
    n=sum(p<=threshold for p in hits);k=sum(p<=threshold for p in pairs)
    both=sum(max(p,q)<=threshold for p,q in zip(hits,pairs))
    check(M==3888 and (n,k,both)==(325,313,305),'counts')
    print('Integer enumeration:',M,'raw and',M,'block tests, hits',n,k,both)
    print('Minimum at time / setting / start',mincase[1:],'raw',float(mincase[0]))
    print('Verified finite confidence limits:',used,'max relative tail error',float(kmax))


if __name__=='__main__':main(*(sys.argv[1:]or ('data','reproduction')))
