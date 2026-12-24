"""Interval ODE comparison and independent joint outer certificate for a dust floor.
Beam_matter supplies only candidate initial conditions and prices."""
from beam_cert import *
ctx.prec=272
def conv(j,x,y):
    return sum((x[k]*y[j-k] for k in range(j+1)),A(0))
def deriv(p,g,n,frozen=False):
    """Taylor coefficients at a point/box. State Y, normalized dust contribution D, speed u, reciprocal s."""
    Y,D,u,s=([v]for v in p)
    E=[];gY=[];R=[]
    for j in range(n):
        h=conv(j,u,u)
        E.append(D[j] if frozen else D[j]+h);gY.append(g*Y[j]);R.append(h)
        Y.append((Y[j]-conv(j,Y,E))/(j+1))
        D.append((3*D[j]-2*conv(j,D,E))/(j+1))
        u.append((-2*conv(j,D,u)-conv(j,gY,R))/(j+1))
        s.append((2*conv(j,D,s)+gY[j])/(j+1))
    return Y,D,u,s
def box(p,h):
    # All states are positive. Keep a small symmetric tube large enough for both signs.
    return [q+arb(0,A(b)*q.upper()) for q,b in zip(p,['.025','.04','.06','.06'])]
def step(p,g,h,order=16,frozen=False):
    W=box(p,h)
    assert min(W)>0
    bounds=deriv(W,g,order,frozen)
    for q,w,z in zip(p,W,bounds):
        assert w.contains(q+arb(0,h)*z[1]),(p,W,h,z[1],g)
    t=deriv(p,g,order-1,frozen)
    power=[A(1)]
    for j in range(order):power.append(power[-1]*h)
    # same Taylor formula for the two integrals, from M'=Y, F'=u
    y=[mulsum(w,power)+b[-1]*power[-1] for w,b in zip(t,bounds)]
    MF=[sum((t[i][j]*power[j+1]/(j+1) for j in range(order-1)),A(0))+
         bounds[i][order-1]*power[-1]/order for i in (0,2)]
    # Bound each variable more tightly using the one-sided full-step enclosure.
    V=[q+A(0).union(h)*z[1]for q,z in zip(p,bounds)]
    Y,D,u,s=V
    slope=2*D*s+g*Y
    potential=3-2*D-(0 if frozen else u*u)
    return y,MF,slope,potential
def backwards(m,v,a,b,n=156):
    """J = int_a^b v [1-m v^2(b^3-r^3)]^(-1/2) dr and dJ/dv."""
    h=m*v*v;M=b**3-a**3
    c=h*M;B=b**3*h
    assert 0<c<A('.71')
    I=b-a;coef=A(1)
    J=I;d=I;cj=A(1)
    for j in range(1,n+1):
        cj*=c
        I=(3*j*B*I-a*cj)/(3*j+1)
        coef=coef*(2*j-1)/(2*j)
        J+=coef*I
        d+=(2*j+1)*coef*I
    # coefficients <=1 and derivative multiplier 2j+1
    tail=(b-a)*cj*c/(1-c)
    return v*(J+arb(0,tail)), d+arb(0,tail*(2*n+3+2*c/(1-c)))
def forward(m,v,a,b):
    t=v/(1+m*v*v*(b**3-a**3)).sqrt()
    L,d=backwards(m,t,a,b)
    return L,d*(t/v)**3
def initial(m,v,a,n=128):
    c=1/v**2-m*a**3
    assert c>0
    h=(a-1)/n
    return h*sum((m*(1+j*h)**3+c*((1+j*h)/a)**6).rsqrt()for j in range(1,n+1))
def path(tr,us,factor=310):
    m=A(tr['m'])
    z=list(map(A,tr['z']))
    v=list(map(A,tr['points'][:2]))
    Y=(1+z[0])*v[1]
    D=3*m*(1+z[0])*Y*Y/2
    minsl=A(100);minpot=A(100)
    Q=[];spans=[];F=A(0);sums=[]
    boot=v[:]
    for i,(sp,c)in enumerate(zip(tr['P'],tr['price'])):
        g,s=A(c),A(sp)
        p=[Y,D,1/s,s]
        U=us[i+1]-us[i];n=int(float(U)*factor)+1
        h=U/n
        L=f=A(0)
        for j in range(n):
            p,res,sl,pt=step(p,g,h)
            minsl=minsl.min(sl);minpot=minpot.min(pt)
            L+=res[0];f+=res[1]
        Y,D,u,s=p
        assert (u*s-1).contains(0) and (D-3*m*(1+z[i+1])*Y**2/2).contains(0)
        Q.append(s);spans.append(L);F+=f
        v.extend([v[-2]+L,Y/(1+z[i+1])])
        sums.append([str(f),str(L)])
    return v,Q,F,minsl,minpot,sums
def audit(tr,factor=310):
    us,y,V=data(tr)
    rlo,rhi=rad(len(y),A('4.585419262999085'))
    m=A(tr['m'])
    v,Q,F,minsl,minpot,sums=path(tr,us,factor)
    assert minsl>0 and minpot>0,(minsl,minpot)
    a=1+A(tr['z'][0])
    minM,d=backwards(m,v[1],A(1),a)
    maxM=initial(m,v[1],a)
    assert minM<v[0]<maxM,(minM,v[0],maxM)
    wh=distance(v,y,V)
    assert wh<rlo,(wh,rlo)
    b=[p-q for p,q in zip(list(map(A,tr['P']))+[A(0)],[A(0)]+Q)]
    prices=list(map(A,tr['price']))
    g=[]
    for j,w in enumerate(b):
        g.extend([(prices[j-1]if j else 0)-(prices[j]if j<len(prices)else 0),w/v[2*j+1]])
    tau=A(tr['tau']);la=A(tr['scale'])
    assert tau>=0 and la>0
    g[0]+=tau;g[1]-=tau*d
    eta=A(0)
    for j,w in enumerate(b):
        i=2*j+1
        lo=y[i]-V[i][i].sqrt()*rhi
        assert lo>0
        eta=eta.max(plus(-w)*V[i][i]/(lo*lo*la))
    assert eta<1
    res=[a-t for a,t in zip(v,y)]
    error=norm([w-la*d for w,d in zip(g,inv(res,V))],V)
    gap=la*(rhi*rhi-wh*wh)/4+error*(rhi+wh)/2+tau*(v[0]-minM)/2
    assert gap>0
    B=m*(sum((q-A(p)-A(c)*(v[2*i+2]-v[2*i]) for i,(q,p,c) in enumerate(zip(Q,tr['P'],tr['price']))),A(0))+tau*(v[1]*d-minM))/2
    assert B>0
    return dict(inv_slope=str(B),m=tr['m'],lower=str(F.lower()),upper=str((F+gap).upper()),gap=str(gap),
        origin=[str(minM),str(v[0]),str(maxM)],reference=[str(i)for i in v],
        segments=sums,eta=float(eta),white=str(wh),error=str(error),
        potential_floor=str(minpot.lower()),slope_floor=str(minsl.lower()),nrate=factor)
def main():
    cases=json.loads((ROOT/'beam_matter.json').read_text(),parse_float=str)
    out=[]
    for tr in cases[1:]:
        try:r=audit(tr)
        except AssertionError:r=audit(tr,970)
        out.append(r)
    return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
