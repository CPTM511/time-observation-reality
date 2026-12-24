"""Certificates for the six-reading equilibrium embedding example and a forbidden interval of rates."""
from flint import arb as R,ctx
ctx.prec=168
from fractions import Fraction as F
import json,itertools,math
def certify(delta):
    p,q,h=R('.98'),R('.24'),R('.5')
    u,v,r=p*p,q*q,h*h
    a,b=(p+q)/2,(p-q)/2
    c,B=(u+v)/2,(u-v)/2
    t=(1-h)/(2*b)
    t=t+(t**2+1).sqrt()
    gap=a-h+2*b*t-(1-a)*t*t
    e=R(str(delta));E=(e*((1+u)**2*(1+v)**2-(u*v)**2)).sqrt()
    ef=E/(2*a*p*q)
    eg=E*a/(B*p*q)
    ez=(e*((1+r)**2+2*c*(1-r)**2)).sqrt()/(h*B)
    m=e/B;en=e*(1+2*c)/B**2;N=(1+en).sqrt()
    Z=(1+c)/B
    tail=(Z*ef+eg+ez)/(b*(t+1/t))
    drift=t*t*(b*m+ef)+2*t*((1-a)*m+b*en+N*ef)+abs(h-a)*en+b*m+N*(ez+eg)
    lift=4*tail*(t*t+2*t*m+N**2).sqrt()
    return dict(del_abs=str(e),t=str(t),gap=str(gap),ef=str(ef),eg=str(eg),ez=str(ez),en=str(en),m=str(m),drift=str(drift),lift=str(lift),slack=str(gap-drift-lift),valid=bool(gap>drift+lift))
def model():
    p,q,h,x=map(F,['.98','.24','.5','2.1'])
    f=[1,1,-1,-1];z=[x,-1/x]*2
    pr=[1/(1+x*x)/2,x*x/(1+x*x)/2]*2
    def block(e):
        a,b,r=(p**e+q**e)/2,(p**e-q**e)/2,h**e
        return [[pr[j]*(1+r*z[i]*z[j]+f[i]*f[j]*(a-b*(z[i]+z[j])+a*z[i]*z[j]))for j in range(4)]for i in range(4)]
    T=block(2);U=block(1)
    assert all(y>0 for t in T for y in t)and any(y<0 for t in U for y in t)
    for i in range(4):
        assert sum(T[i])==sum(U[i])==1
        for j in range(4):
            assert T[i][j]*pr[i]==T[j][i]*pr[j]
            assert sum(U[i][k]*U[k][j]for k in range(4))==T[i][j]
    def obs(y):
        m=list(pr)
        for i in range(max(y)+1):
            if i:m=[sum(m[j]*T[j][k]for j in range(4))for k in range(4)]
            if i in y:m=[m[j]*f[j]for j in range(4)]
        return sum(m)
    for i in range(1,5):
        assert obs([0,i])==(p**(2*i)+q**(2*i))/2
    for k in [1,2]:
        assert obs([0,1,1+k,2+k])==obs([0,1])**2+((p*p-q*q)/2)**2*h**(2*k)
    def cyl(y):
        m=list(pr)
        for i,s in enumerate(y):
            if i:m=[sum(m[j]*T[j][k]for j in range(4))for k in range(4)]
            m=[m[k]if f[k]==s else 0 for k in range(4)]
        return sum(m)
    words=list(itertools.product([1,-1],repeat=5))
    assert sum(map(cyl,words))==1 and all(cyl(y)==cyl(y[::-1])for y in words)
    readings=[obs([0,i])for i in range(1,5)]+[obs([0,1,1+i,2+i])for i in [1,2]]
    return dict(stationary=list(map(str,pr)),P=[[str(g)for g in row]for row in T],Pmin=float(min(map(min,T))),Umin=float(min(map(min,U))),readings=list(map(str,readings)),reading_numeric=list(map(float,readings)),cylinders={''.join('+'if e==1 else '-'for e in y):str(cyl(y))for y in words})
def forbidden():
    b=F(15,16)
    def poly(x):return x**3-3*b*x**2+x+b
    ans=[]
    for i,(a,c)in enumerate([(1,F(3,2)),(F(3,2),F(23,10))]):
        a,c=F(a),F(c)
        assert poly(a)*poly(c)<0
        for _ in range(72):
            m=(a+c)/2
            if poly(a)*poly(m)<0:c=m
            else:a=m
        ans.append([[str(x),str(b*(x-1/x)),float(b*(x-1/x))]for x in (a,c)])
    return ans
if __name__=='__main__':
    print(json.dumps(dict(model=model(),cert=[certify(v)for v in ['1e-8','4e-8','5e-8','6e-8','1e-7']],roots=forbidden()),separators=(',',':')))
