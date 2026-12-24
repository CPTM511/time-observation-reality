"""Independent, high precision confirmatory calculations for planned tests."""
import csv
from flint import arb as F,ctx
from pair_screen import save,out
from math import comb
ctx.prec=192
H=F(2).sqrt();G=F(3).sqrt();J=F(6).sqrt()
def mart(r):
    st=r['design']
    R,x,t,m=[F(r[k])for k in ['R','stake','tau','allowance']]
    f=1/H;z=1/G;v=R*f
    s=(1-R*f*z+R/G)/2;e=(1-R*f*z-R/G)/2
    P=[];U=[]
    def extend(p,c,y):
        U.extend(y);P.extend([c*q for q in p])
    if st in ['current','inner']:
        if st=='current':
            prob=F(4612)/6000
            cells=[F(i)/3000 for i in (38,316,2149,497)]
            coeff=[4,F('1.25'),F('.25'),F('.8')]
            c=F('.25')
        else:
            prob=(1+v)/2
            cells=[(1-R)/4,(1+R+2*v)/4,(1+R-2*v)/4,(1-R)/4]
            coeff=[4,F('.125'),F('.25'),8]
            c=F('.375')
        extend([prob,1-prob],F(2)/3,[3*(u/H-c)for u in (1,-1)])
        extend(cells,F(1)/3,[3*(2*c-y) for y in coeff])
    else:
        if st=='W':
            a=F('.4');b=F('.2');g=F('.4')
            extend([(1+v)/2,(1-v)/2],a,[(2*u-F(4)/3)/a for u in (1,-1)])
            extend([(1+v)/2,(1-v)/2],b,[(u-F(2)/3)/b for u in (1,-1)])
            c=F(2)
        else:
            a=F('.36');g=1-a
            c=2*H-(F(100-int(st[1:]))/100)/(2*H+F(7).sqrt())-f
            extend([(1+v)/2,(1-v)/2],a,[(u-f)/a for u in (1,-1)])
        extend([s/2,e/2,1-(s+e)/2],g,[(w-c)/g for w in (2*J-G,-2*J-G,G)])
    assert sum(P).contains(1)and min(P)>0
    mul=[1+x*(y-m)for y in U]
    assert min(mul)>0
    L=sum(p*(-t*u.log()).exp()for p,u in zip(P,mul)).log()
    ans=-(6*t+1)*F(10).log()/L
    n=int(r['N'])
    assert n-1<ans<n
    return [r['id'],n,ans.str(22),min(mul).str(22)]
def verify_current(r,raw):
    n=int(raw['n']);K=int(raw['hits'])
    M=F((2*n+1)*comb(n+3,3)*153216*100).log()
    T=[F(r[c])for c in ('theta1','theta2')]
    w,c=F(r['step']),F(r['offset'])
    scores=[1/H-c,-1/H-c]+[2*c-q for q in T+[1/q for q in T]]
    counts=[K,2*n-K]+[int(raw[k])for k in ['pp','pm','mp','mm']]
    loge=sum(q*(1+w*t).log()for q,t in zip(counts,scores))
    a=(loge-M)/(n*w*(H-min(T+[1/q for q in T])))
    assert abs(a-F(r['certified']))<F('1e-10')
    return [r['t'],r['i'],r['j'],a.str(22)]
def run():
    def get(n):
        with (out/(n+'.csv')).open()as f:return list(csv.DictReader(f))
    tests=[mart(r)for r in get('replication')]
    assert len(tests)==32
    save('replication_bounds','id N exact_threshold min_factor',tests)
    certs=[verify_current(r,v)for r,v in zip(get('j_contamination'),get('retained'))]
    save('j_robust_bounds','t i j lower',certs)
    a=[]
    for z in ['1','.999','.995','.99','.98','.97','.95']:
        r=F(z)
        fidelity=1-(2*H+F(7).sqrt())*2*H*(1-r)
        acc=(1+(3*r*r*(1-r*r)/(2-F('1.5')*r*r)).sqrt())/2
        a.append([z,fidelity.str(20),acc.str(20)])
    save('external','R F_min guessing_upper',a)
if __name__=='__main__':run()
