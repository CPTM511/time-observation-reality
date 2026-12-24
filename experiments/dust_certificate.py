"""Uniform lower bound for every nonnegative choice of decay rate. Integer polynomials and interval logs."""
import json,math
from flint import arb as A,ctx
from math import comb,lcm
ctx.prec=210
D=10**12
data=[
(.1,{1:20252716023,2:11627565729,8:193518980443,9:23696479670,20:750904258135},
 {1:20000000000,4:66555724352,16:813444275648,40:100000000000},52000000),
(.01,{1:20000000000,2:2126938674,6:76594789479,13:213948195142,14:180529415634,20:506800661071},
 {1:20223916856,4:20875057399,9:182172776028,18:766728249717,40:10000000000},40000),
(.001,{1:20000000000,2:54479235,3:1174862576,5:32152232411,9:153243770846,16:362422357118,20:430952297814},
 {1:20007200186,4:12028658088,7:84721837875,12:211692089412,19:670550214439,40:1000000000},36)]
def bern(poly):
    n=len(poly)-1
    den=lcm(*(comb(n,j)for j in range(n+1)))
    return [sum(poly[j]*(den//comb(n,j))*comb(k,j)for j in range(k+1))for k in range(n+1)]
def prove(v,depth=0):
    if min(v)>=0:return [1,depth]
    assert depth<45 and v[0]>=0 and v[-1]>=0, (depth,v[0],v[-1])
    L=[];R=[]
    while v:
        L.append(v[0]<<(len(v)-1));R.append(v[-1]<<(len(v)-1))
        v=[a+b for a,b in zip(v,v[1:])]
    x,y=prove(L,depth+1),prove(R[::-1],depth+1)
    return [x[0]+y[0],max(x[1],y[1])]
def certify(p,a,b,gam):
    assert sum(a.values())==sum(b.values())==D and b[40]==round(p*D)
    assert min(a.values())>0 and min(b.values())>0 and min(a)>=1 and max(a)<=20
    assert all(1<=k<=20 or k==40 for k in b)
    P=[0]*81;Q=P[:];R=P[:]
    delta={.1:1000,.01:30,.001:2}[p]
    for j,x in a.items():
        P[j]+=gam*x*D
        for k,y in a.items():P[j+k]-=gam*x*y
    for j in range(41):
        v=b.get(j,0)-a.get(j,0)
        Q[j]=10000*v+delta*a.get(j,0)
        R[j]=-Q[j]
        for k in range(41):P[j+k]-=D*v*(b.get(k,0)-a.get(k,0))
    R[0]+=delta*D
    parts=[prove(bern(f))for f in [P,Q,R]]
    f=1-A(gam)/D/(2*(1+(1-A(delta)/10000).sqrt())**2)
    e=(A(5)/100*4/5).sqrt()+(A(95)/100/5).sqrt()
    n=int((e.log()/f.log()).ceil().unique_fmpz())
    assert f**(n-1)>e and f**n<e
    return dict(p=p,lr=1-delta/10000,gamma=gam/D,proof=parts,n=n,affinity=f.str(35),short=a,long=b)
if __name__=='__main__':print(json.dumps([certify(*row)for row in data]))
