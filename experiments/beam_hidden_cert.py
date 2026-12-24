"""Five-dimensional hidden-strain problem: arbitrary-node outer certificate and explicit inner realization.
The relative error limit t=∞ certifies unbounded extension in physical affine parameter."""
from flint import arb,ctx
import json
ctx.prec=248
def A(x):return arb(str(x))if not isinstance(x,arb)else x
p=A(5)/8;q=1-p;delta=p/q
def proof(w,b,rate):
    d=[-b,b,-b];l=list(map(A,[0,'.2','.31']))
    z=[A(i+1).log()for i in range(3)]
    k=q*(delta*d[0]/3).exp()
    cost=-w[0]*(1-k)-w[2]*rate
    adj=[w[0]*p/3*(delta*d[0]/3).exp(),A(0),A(0)]
    for i in range(2):
        h=z[i+1]-z[i];u=d[i+1]-d[i];r=l[i+1]-l[i]
        R=(p*(h+u/3-r)).exp()
        if w[i+1]==0:
            cost+=w[i]*(R-1)
            c=w[i]*p/3*R
        else:
            y=(w[i+1]/w[i]).log()/2
            H=(p/3*(2*(h-y)**2+(h+u-y)**2)+q*(y+delta*r)**2).sqrt()
            m=2*(w[i+1]*w[i]).sqrt()
            cost+=m*H.cosh()-w[i+1]-w[i]
            c=m*H.sinh()/H*p/3*(h+u-y)
        adj[i]-=c;adj[i+1]+=c
    assert cost>0 and adj[0]>0 and adj[1]<0 and adj[2]>0,(cost,adj)
    return cost
def solve(y,a,large=False):
    j=A(-2048 if large else -64);k=A(4)
    def ab(z):
        h=(z*z+y*y).sqrt()
        r=h.cosh()
        m=z*(h.sinh()/h)
        return z.exp()*(r-m),(-z).exp()*(r+m)
    assert ab(j)[0]<a<ab(k)[0]
    for _ in range(152 if large else 124):
        n=(j+k)/2
        x=ab(n)[0]
        if x<a:j=n
        elif x>a:k=n
        else:
            assert k-j<A("1.e-22")
            break
    return ab(j.union(k))[1]
def upper(d,free=False,large=False):
    l=list(map(A,[0,'.2','.31']))
    z=[A(i+1).log()for i in range(3)]
    v=1-q*(delta*d[0]/3).exp()
    for i in [0,1]:
        h=z[i+1]-z[i];u=d[i+1]-d[i];r=l[i+1]-l[i]
        R=(p*(h+u/3-r)).exp()
        a=(1+v)/R
        y=(p*q*(h+u/3+delta*r)**2+2*p*u**2/9).sqrt()
        assert a>1 and y>0
        if free and i==1:return a-1
        v=1-solve(y,a,large and i==1)/R
    return v
def run():
    rows=json.load(open('beam_hidden.json'),parse_float=str)
    out=[]
    for row in rows:
        idx=row['index'];w=list(map(A,row['weights']))
        t=A(0)if abs(idx)==81 else A(10)**(A(idx)/20)
        rate=1/t if t>0 else A(0)
        b=A(row['d']);r=A('3.e-11')
        cost=proof(w,b-r,rate)
        a=b+r
        v=upper([-a,a,-a],idx==-81)
        assert v+rate>0
        out.append([idx,str(t),str(b-r),str(b+r),float(cost),float((v+rate).lower())])
    extra=[]
    for h in ['.01','.012','.02','.03','.04','.05','.06','.08','.10']:
        v=upper([A(0),A(0),-A(h)],False,True)
        extra.append(dict(h=h,slope=str(v),length=str(-1/v)if v<0 else 'unbounded'))
    return dict(bounds=out,extra=extra)
if __name__=='__main__':print(json.dumps(run(),indent=2))
