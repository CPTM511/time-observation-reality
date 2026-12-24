"""Certify the stated finite decay schedules over all t in [0, 5/2]. No optimization dependency."""
from math import comb, factorial
from flint import arb as A,ctx
import json
ctx.prec=200
L=10**12
def series(row):
    nb=row['nb']
    for raw in row['schedule']:
        r=raw[0];vals=[0]+raw[1:]+[0]
        assert len(vals)==nb+2
        for j in range(nb+1):
            if vals[j+1]!=vals[j]:
                yield A(vals[j+1]-vals[j])/r,A(j*r)/(nb*L)
def check(row):
    N=32;den=50;data=list(series(row))
    U,B,T=(A(x)/L for x in row['limits'])
    h0=A(1)/den
    blocks=[]
    def test(i,m):
        l=A(i)/(den*m);h=h0/m
        terms=[A(0) for _ in range(N+1)]
        rem=A(0)
        for a,r in data:
            f=a*(-r*l).exp()
            terms[0]+=f
            for j in range(1,N+1):
                f*=-r*h/j
                terms[j]+=f
            rem+=abs(f)*r*h/(N+1)
        # At 0 the constant term vanishes identically. Divide by the local coordinate v in [0,1].
        if not i:
            assert 0 in terms[0]
            terms=terms[1:]
        d=len(terms)-1
        for j in range(d+1):
            val=sum(terms[k]*comb(j,k)/comb(d,k)for k in range(j+1))
            x=l+h*j/d if i else h
            if not (val-rem>x*(T if i>=2*den*m else B) and (i>=den*m or val+rem<x*U)):
                assert m<=2**14, (i,m,j,val,x,row['pp'])
                test(2*i,2*m);test(2*i+1,2*m);return
        blocks.append((i,m))
    for i in range(den*5//2):test(i,1)
    norm=sum(max(map(abs,y[1:])) for y in row['schedule'])
    offset=A(sum(sum(y[1:]) for y in row['schedule']))/(2*L*row['nb'])
    p=A(1)/row['pp'];gap=(1-p)*B+p*T-U
    assert gap>0
    n=((A(20).log().sqrt()+A(5).log().sqrt())**2*(A(norm)/L)**2/(2*gap**2)).ceil().unique_fmpz()
    theta=(U-offset)+A(norm)/L*(A(20).log()/(2*int(n))).sqrt()
    assert theta-(U-offset)>0 and (1-p)*B+p*T-offset-theta>=A(norm)/L*(A(5).log()/(2*int(n))).sqrt()
    return dict(pp=row['pp'],limits=row['limits'],width=norm,offset=float(offset),threshold=theta.str(40),gap=float(gap),n=int(n),
                leaves=len(blocks),maxsplit=max(y for x,y in blocks))
if __name__=='__main__':
    print(json.dumps([check(row)for row in json.load(open('dust_menu.json'))]))
