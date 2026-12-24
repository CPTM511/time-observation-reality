"""Read rounded protocols as exact decimals; verify the finite counts with Arb."""
from pair_screen import out,save
import csv
from flint import arb as F,ctx
ctx.prec=192
def verify(record):
    def data(s):return [F(record[i]) for i in s.split()]
    r,h,d,f,z,a,u,t,w,l,b,v=data('R eta delta f z alpha u t w tau null_sum null_ratio')
    assert all(0<x<1 for x in (f,z,a,u,t,w,l,b,v)) and 0<r<=1 and 0<h<=1 and d>=0
    m=r*((1-f*f)*(1-z*z)).sqrt()
    s=h*(1-r*f*z+m)/2;e=h*(1-r*f*z-m)/2
    def categories(v0,s0,e0):
        return [a*(1+v0)/2,a*(1-v0)/2,(1-a)*s0/2,(1-a)*e0/2,(1-a)*(1-(s0+e0)/2)]
    P=categories(r*f,s,e)
    s0=b/(1+v*v);e0=s0*v*v
    Q=categories(1-s0*(1-v)**2,s0,e0)
    E=[1+w*(1-t)/a,1-w*(1+t)/a,
       1+w*(2*(1-u)-1-d+t)/(1-a),1+w*(2*(1-1/u)-1-d+t)/(1-a),1+w*(t-1-d)/(1-a)]
    assert all(x>0 for x in P+Q+E)
    assert sum(P).contains(1) and sum(Q).contains(1)
    H=F(10**6).log();M=F(10).log()
    U=(l*H+M)/(-sum(p*(-l*e1.log()).exp()for p,e1 in zip(P,E)).log())
    KL=sum(p*(p/q).log()for p,q in zip(P,Q))
    rel=F('.9')*F(900000).log()+F('.1')*(F('.1')/F('.999999')).log()
    L=rel/KL
    C=(1/u-u)/2
    eps=(d*(u+1/u+d)/(2*C)).asin()*180/F.pi()
    nn=int(record['sufficient']);n0=int(record['lower'])
    assert nn-1<U<nn and n0-1<L<n0
    return [record['id'],n0,nn,L.str(22),U.str(22),eps.str(22),min(E).str(22)]
def run():
    with (out/'trials.csv').open() as source:
        rows=[verify(r)for r in csv.DictReader(source)]
    print(rows[5])
    save('bound_certificate','id lower sufficient KL_ratio Chernoff_ratio degrees min_factor',rows)
if __name__=='__main__':run()
