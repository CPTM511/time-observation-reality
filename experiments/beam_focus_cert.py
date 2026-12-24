"""Independent support-plane and route checks for the synthetic optical triplet.
Uses natural logarithms and exact unit intervals. Actual experiments need their own error model."""
from flint import arb,ctx
import json
ctx.prec=220
def A(x):return x if isinstance(x,arb)else arb(str(x))
def arr(x):return list(map(A,x))
p=A('.75');q=1-p
def sample(d):
    return [(A(i+1).log()+d[2*i],j+d[2*i+1])for i,j in enumerate(arr([0,'.2','.31']))]
def S(t,w):
    (d,e),(D,E),(u,v)=t
    x=((1-w)/w).log()/2
    h=(p*(D-d-x)**2+q*(x+3*(E-e))**2).sqrt()
    M=2*(w*(1-w)).sqrt()
    b=(1-w)*(p*(u-D+E-v)).exp()
    c=w*q*(3*(d+e)).exp()
    f=M*h.cosh()-1+b-(1-w)-w+c
    a=M*p*h.sinh()/h
    X=a*(D-d-x);Y=a*(x+3*(E-e))
    grad=[3*c-X,3*c-Y,X-b*p,Y+b*p,b*p,-b*p]
    return f,grad
def reach(t,q=q):
    p=1-q
    delta=p/q
    (d,e),(D,E),(u,v)=t
    R=(p*(D-d-E+e)).exp()
    y=(p*q).sqrt()*(D-d+delta*(E-e))
    a=(2-q*(delta*(d+e)).exp())/R
    assert a>1 and y>0
    def ab(z):
        h=(z*z+y*y).sqrt()
        c=h.cosh();s=h.sinh()/h
        return z.exp()*(c-z*s),(-z).exp()*(c+z*s)
    l=A(-8);r=A(8)
    assert ab(l)[0]<a<ab(r)[0]
    for j in range(120):
        m=(l+r)/2
        z=ab(m)[0]
        if z>a:r=m
        else:assert z<a;l=m
    f=2-ab(l.union(r))[1]/R-(p*(u-D+E-v)).exp()
    return f,l.union(r)
def phi(z):return (1+(z/A(2).sqrt()).erf())/2
def main():
    t=sample(arr([0]*6))
    pairs=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        d,e=t[i];D,E=t[j]
        u=(1-q*(3*(d+e-A(i+1).log())).exp())/(i+1)
        pairs.append((1+(j-i)*u)/(p*(D-d-E+e)).exp()-1)
    assert min(pairs)>0
    f,z=reach(t);assert f<0
    sig=arr([-1,1,1,-1,-1,1])
    dl=A('.004684532902');du=A('.004684532904')
    e=sample([a*dl for a in sig])
    y,g=S(e,A('.20481223'))
    assert y>0 and all(i*j<0 for i,j in zip(g,sig))
    assert reach(sample([a*du for a in sig]))[0]>0
    # Exact supporting bound on Euclidean radius and a strictly feasible displacement.
    d=arr(['-.0007331579089985184','.003146262793383036','.003555991025052953','-.0073612866806153435','-.0035189285016433707','.0035189285016433707'])
    f,h=S(sample(d),A('.19473496881328012'))
    dist1=(f-sum(i*j for i,j in zip(h,d)))/sum(i*i for i in h).sqrt()
    assert dist1>A('.01010127810')
    w=[t*A('1.000000001')for t in d]
    dist2=sum(i*i for i in w).sqrt()
    assert reach(sample(w))[0]>0 and dist2<A('.01010127813')
    # Joint calibration. At fixed readings, the physical slope term is minimized at the earliest s1
    # for this witness. T12 smallest, T23 largest, independent relative errors.
    logs=sample([a*A('.004')for a in sig])
    w0=A('.20481223')
    f,g=S(logs,w0)
    d,e=logs[1];u,v=logs[2]
    term2=(1-w0)*((p*(u-d+e-v)).exp()-1)
    term1=f+w0*p-term2
    assert term2>0 and term1<0
    # Convex lower bound for each summand independently over the log box.
    # At the chosen corner: first gradients = [-X,-Y,X,Y,0,0] ; second=[0,0,-b,b,b,-b].
    b=g[4]
    p1=[g[0]-p*w0,g[1]-p*w0,g[2]+b,g[3]-b,A(0),A(0)]
    p2=[A(0),A(0),-b,b,b,-b]
    p0=[p*w0,p*w0,A(0),A(0),A(0),A(0)]
    den=A(1)+arb(0,A('.002'))
    grad=[v0/den+v1/den+v2/den for v0,v1,v2 in zip(p0,p1,p2)]
    err=(term1-w0*p)/A('.998')+term2/A('1.002')
    assert err>0 and all(i*j<0 for i,j in zip(grad,sig))
    n={}
    # Sigma is per one coordinate, single full sample of 6 values.
    a=A('1.64485362694');b=A('1.64485362696')
    assert phi(a)<A('.95')<phi(b)
    for s in ['.01','.02','.03','.05','.10']:
        for k in range(1,1001):
            if phi(A(k).sqrt()*dist1/A(s)-b)>A('.90'):
                assert phi(A(k-1).sqrt()*dist2/A(s)-a)<A('.90')
                n[s]=k
                break
    assert len(n)==5
    test_lo=A('.39763038755')
    test_hi=A('.39763038757')
    assert reach(t,test_lo)[0]<0 and reach(t,test_hi)[0]>0
    assert reach(t,A('.375'))[0]<0 and reach(t,A('.5'))[0]>0
    gap=(A(5)/12*A(2).log()**2+A(3)/8*(A(1)/3)**2).sqrt().exp()
    assert gap<2
    return dict(qcrit=list(map(str,[test_lo,test_hi])),hidden=str(gap),pair=list(map(str,pairs)),box=list(map(str,[dl,du])),L2=list(map(str,[dist1,dist2])),
                   normal=list(map(str,h)),margin=str(err),counts=n,z=str(z))
if __name__=='__main__':print(json.dumps(main(),indent=2))
