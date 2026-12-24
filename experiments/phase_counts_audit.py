"""Alternative finite tests. No scientific packages. Sum failures from zero with
55-digit Decimal probabilities reconstructed from the stated radicals, including
all integers between the two proposed sample sizes and the preceding one.
"""
import json
from decimal import Decimal as D,getcontext
from pathlib import Path
getcontext().prec=55
R=Path(__file__).absolute().parent
base=json.loads((R/'phase_tests.json').read_text())
t=D(1)/2+D(3).sqrt()/4
pR=(1+(D(5)/6).sqrt())/2
qR=(1+D(5)/4/D(2).sqrt())/2
alpha=D('.01');target=D('.9')
def gate(n,q):
    a=q**n;z=D(0);f=0;odds=(1-q)/q
    while z+a<=alpha:
        z+=a
        f+=1
        a=a*(n-f+1)/f*odds
    return f,(alpha-z)/a,z
def energy(n,f,p,r):
    a=p**n;z=D(0);odds=(1-p)/p
    for i in range(f):
        z+=a
        a=a*(n-i)/(i+1)*odds
    return z+r*a,z
def main():
    out={}
    params={'ideal':('0','1','0','0'),'99':('0','.99','0','0'),
            'phase':('.05','1','0','0'),'guarded':('.05','.995','.001','.001'),
            'break':('.05','.99','.002','.003')}
    for name,x in base['cases'].items():
        if name.startswith('tetra_'):p=(D(1)+D(name.split('_')[1]))/2;q=t
        else:
            e,v,spam,loss=map(D,params[name.split('_')[1]])
            p=D('.5')+v*(pR-D('.5')-2*e*e)-spam-loss
            q=qR+spam
        if q>=p:
            assert x['possible']==False
            out[name]=dict(positive_effect=False)
            continue
        assert abs(D(str(x['p']))-p)<D('1e-14') and abs(D(str(x['q']))-q)<D('1e-14')
        r0=x['min_random']['n'];r1=x['min_nonrandom']['n']
        a=[];b=[]
        for n in range(r0-1,r1+1):
            f,r,z=gate(n,q)
            v,y=energy(n,f,p,r)
            if n>=r0:a.append(v)
            if n<r1:b.append(y)
            if n==r0-1:
                assert v<target;prior=v
            if n==r1:
                assert n-f==x['min_nonrandom']['at'] and y>=target
                assert abs(z-D(str(x['min_nonrandom']['size_nonrandom'])))<D('1e-10')
                assert abs(y-D(str(x['min_nonrandom']['power_nonrandom'])))<D('1e-10')
        assert min(a)>=target and max(b)<target
        out[name]=dict(randomized_below_by=str(target-prior),randomized_above_by=str(a[0]-target),
                previous_best_nonrandom_shortfall=str(target-max(b)),threshold=n-f+1,
                size=str(z),power=str(y),n=n)
    return dict(meaning='numbers from count of failures, powers of exact radicals to 55 digits',checks=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
