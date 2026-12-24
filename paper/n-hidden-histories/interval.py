"""Independent rational and Arb verification of rounded drift limits.
No logarithm, floating eigenvalues, model fitting, or root finder."""
from pathlib import Path
from fractions import Fraction as Fr
from itertools import product
from math import comb
from scipy.io import loadmat
from flint import arb,ctx
import csv
ctx.prec=128
root=Path(__file__).resolve().parent
out=root/'results'
src=root.parent/'b-ion-records'/'data'
def ball(v):return arb(v.numerator)/v.denominator
def patterns():
    t0=[2,5,10,20,30,40,50,65,80,100]
    r0=[1,10,20,40,70,100]
    b0=[1025,1100,1250,1500,2000,3000,5000,9000,17000,35000]
    counts=[comb(10,i)*comb(10,j)for i,j in product(range(11),repeat=2)]
    a=[]
    for u,v in product(t0,r0):
        h=[Fr(u,100)**(i+j)*Fr(v,100)**abs(i-j) for i,j in product(range(11),repeat=2)]
        H=sum(x*y for x,y in zip(h,counts))/2**20
        for den in b0:
            b=Fr(den,1000)
            x=[b/(1+(b-1)*z/H) for z in h]
            assert all(0<s<=b for s in x)
            assert sum(c/s for c,s in zip(counts,x))==2**20
            c=b*Fr(101,100)
            a.append((b,c,[ball(c-s)for s in x]))
    assert len(a)==600
    return a
def proof():
    props=patterns()
    z=(src/'settings.txt').read_text().splitlines().index('Z'*20)
    raw=loadmat(src/'data_20.mat')['data'][0]
    claims=list(csv.DictReader((out/'drift.csv').open()))
    ans=[]
    for j,u in enumerate(raw):
        f=[0]*121
        n=len(u[z])-1
        for w in u[z,1:]:
            x=format(int(w),'020b')
            f[11*x[::2].count('1')+x[1::2].count('0')]+=1
        num=[]
        for b,c,t in props:
            p=arb(1)
            for l,a in enumerate(f):
                if a:p*=t[l]**a
            num.append(p)
        for r in claims[j*3:j*3+3]:
            assert Fr(r['ms'])==Fr(j,2)
            e=Fr(r['error'])
            val=int(Fr(r['upper'])*10**5)
            bounds=[]
            for cut in [val,val+1]:
                x=Fr(cut,10**5)
                q=sum(a/ball(c-max(0,x-b*e))**n for a,(b,c,t)in zip(num,props))/600
                bounds.append(q)
            assert bounds[0]<1600 and bounds[1]>1600
            ans.append([r['ms'],r['error'],str(Fr(val,10**5)),str(Fr(val+1,10**5)),str(bounds[0]),str(bounds[1])])
    with (out/'rigorous.csv').open('w',newline='')as f:
        csv.writer(f,lineterminator='\n').writerows([['ms','tv','lower_test_point','certified_upper','E_left','E_right'],*ans])
    print('rigorous intervals',len(ans))
if __name__=='__main__':proof()
