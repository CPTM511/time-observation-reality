"""Rigorously enclose whole-curve certificates from suggested parameters.
Only shared dependencies: the public-data parser and error arithmetic of bao_proof."""
from bao_proof import A,arb,ctx,mulsum,distance,data,norm2,ROOT
from math import factorial
import json
ctx.prec=240
def plus(x):return x.max(A(0))
def lin(g,V):return [mulsum(g,row)for row in V]
def norm(g,V):return norm2(g,V).sqrt()
def inv(g,V):
    w=[]
    for j in range(0,len(V),2):
        a,b,c=V[j][j],V[j+1][j],V[j+1][j+1]
        r,s=g[j],g[j+1]; d=a*c-b*b
        assert d>0 and a>0
        w.extend([(r*c-s*b)/d,(s*a-r*b)/d])
    return w
def rad(n,r):
    assert n%2==0
    def cover(x):return (-x).exp()*sum(x**j/factorial(j)for j in range(n//2))
    if r in (1,2):return r,r
    d=A('1.e-12')
    assert cover((r-d)**2/2)>A('.05')>cover((r+d)**2/2)
    return r-d,r+d
def segment(Y,L,P,Q,m,full=False):
    # s affine on normalized raw interval. Split at the cap.
    if P<m and Q>m:
        h=(m-P)/(Q-P)*L
        Y1,u,f=segment(Y,h,P,m,m)
        Y2,v,g=segment(Y1,L-h,m,Q,m)
        return Y2,u+v,f+g
    if Q<m and P>m:
        h=(m-P)/(Q-P)*L
        Y1,u,f=segment(Y,h,P,m,m)
        Y2,v,g=segment(Y1,L-h,m,Q,m)
        return Y2,u+v,f+g
    if P<m or Q<m:
        assert not (P>m or Q>m)
        h=1-1/m**2
        y=Y+L*h
        assert y>0
        u=(y/Y).log()/h
        return y,u,u/m
    assert P.min(Q)>0 and L>0
    d=(Q-P)/L
    y=Y+L-L/(P*Q)
    a=Y*P;b=P-1/P+d*Y
    assert Y>0 and y>0
    # if upward-opening with interior min, need the discriminant sign
    assert d<0 or b>0 or b+2*d*L<0 or 4*a*d>b*b
    h=2*a+b*L
    assert h>0
    w=4*a*d-b*b
    if w>0:
        k=w.sqrt()
        f=2*(L*k/h).atan()/k
    else:
        assert w<0
        k=(-w).sqrt()
        assert L*k<h
        f=2*(L*k/h).atanh()/k
    u=(y*Q/a).log()/2+(P-b/2)*f
    return y,u,f
def reference(tab,us):
    t=list(map(A,tab['params']))
    z=list(map(A,tab['z'])); n=len(z)-1
    L=t[2:2+n];P=t[2+n:2+2*n];Q=t[2+2*n:-1]
    cap=A(tab['E']).rsqrt()
    Y=(1+z[0])*t[1]; pred=[t[0],t[1]]
    F=A(0);D=[];schedule=[]
    for j in range(n):
        W=P[j];U=Q[j]
        k=L[j]/((1+z[j])*A(tab['prediction'][2*j+1]))
        goal=us[j+1]-us[j]
        margin=A('3e-12')
        assert segment(A(1),k-margin,W,U,cap)[1]<goal<segment(A(1),k+margin,W,U,cap)[1]
        # Interior Y0=1 on this compact bracket requires a positive denominator at every t.
        lo,hi=k-margin,k+margin
        for _ in range(60):
            h=(lo+hi)/2
            val=segment(A(1),h,W,U,cap)[1]
            if val<goal:lo=h
            else:
                assert val>goal
                hi=h
        k=lo.union(hi)
        assert 1-k*(A(tab['E'])-1)>0
        end,u,f=segment(A(1),k,W,U,cap)
        assert u.overlaps(goal)
        L[j]=k*Y
        Y*=end;F+=f
        pred.extend([pred[-2]+L[j],Y/(1+z[j+1])])
        D.append((U-W)/L[j])
        schedule.append([str(L[j]),str(f),str(end)])
    b=[a-v for a,v in zip(P+[A(0)],[A(0)]+Q)]
    g=[]
    for j in range(n+1):
        g.extend([(D[j-1] if j else 0)-(D[j] if j<n else 0),b[j]/pred[2*j+1]])
    return F,pred,P,Q,b,g,schedule
def outer(tab,us,y,V,rlo,rhi):
    E=A(tab['E'])
    F,v,P,Q,b,g,schedule=reference(tab,us)
    h=[i-j for i,j in zip(v,y)]
    white=distance(v,y,V)
    assert white<rlo
    z=A(tab['z'][0])
    assert v[1]*z<v[0]<v[1]*((1+z)**E-(1+z))/(E-1)
    lam=A(tab['scale']);assert lam>0
    er=norm([a-lam*w for a,w in zip(g,inv(h,V))],V)
    Y=v[1::2]
    sig=[V[j][j].sqrt()for j in range(1,len(v),2)]
    high=[a+rhi*t for a,t in zip(y[1::2],sig)]
    low=[a-rhi*t for a,t in zip(y[1::2],sig)]
    assert min(low)>0
    # Knots with negative coefficients. Remainder of log x about v is >= -(x-v)^2/(2 low^2).
    charge=[plus(-w)for w in b];loss=[];cut=False
    for j,(p,q)in enumerate(zip(P,Q)):
        amin=p.min(q)
        if amin<E.rsqrt():cut=True
        else:assert amin>E.rsqrt()
        M=high[j]/Y[j+1]
        D=plus(p-q)*M
        ratio=2*((high[j]/low[j+1]).log()+(Y[j]/Y[j+1]).log())/amin.max(E.rsqrt())
        loss.append(D*ratio)
        charge[j]+=2*D
    lam_cost=[n*(t/a)**2/lam for n,t,a in zip(charge,sig,low)]
    eta=max(lam_cost);rho=max(loss)
    assert rho<1 and eta<1
    # ∇·(data-ref) <= λ/2(R²-r²-||Δ||²)+err ||Δ||; ||Δ||<=R+r.
    gap=lam/4*(rhi**2-white**2)+er/2*(rhi+white)
    assert gap>0
    return dict(lower=str(F.lower()),upper=str((F+gap).upper()),scope='bounded' if cut else 'all positive-energy slopes',
        white=str(white),points=[str(i)for i in v],schedule=schedule,gap=str(gap),grad_error=str(er),
        slope_charges=[str(i)for i in loss],knot_charges=[str(i)for i in lam_cost],lambda_price=str(lam),
        charge_limits=[float(eta),float(rho)],b=[float(i)for i in b])
def rows(f,x):
    n=len(x); E=A(f['E']); z=list(map(A,f['z']))
    def unit(i):return [A(int(i==j)) for j in range(n)]
    out=[[]for _ in range(5)]
    for k in range(len(z)-1):
        i=2*k
        h=unit(i);j=unit(i+2);u=unit(i+1);v=unit(i+3)
        a=1+z[k];B=1+z[k+1];r=(x[i+1]/x[i+3])**(1/E)
        # At slightly nonphysical numerical cuts, thresholds need clipping for a valid support.
        r=r.max(A(1)).min(B/a)
        l=a*(1-r**(1-E))/(E-1);m=B-a*r
        w=B/r-a;d=B*(r**(E-1)-1)/(E-1)
        out[0].append([b-c-l*p-m*q for b,c,p,q in zip(j,h,u,v)])
        out[1].append([c-b+w*p+d*q for b,c,p,q in zip(j,h,u,v)])
        out[2].append([p-q for p,q in zip(u,v)])
        out[3].append([q-p*(a/B)**E for p,q in zip(u,v)])
    out[4]=[[a-z[0]*b for a,b in zip(unit(0),unit(1))],
        [b*((1+z[0])**E-1-z[0])/(E-1)-a for a,b in zip(unit(0),unit(1))]]
    return sum(out,[])
def endpoint(tab,t,y,V,rlo,rhi):
    cand=list(map(A,t['inner'])); E=A(tab['E']); sig=A(t['sig'])
    assert min(cand)>0
    v=[mulsum(c,cand) for c in rows(tab,cand)]
    assert min(v)>0 and distance(cand,y,V)<rlo
    cut=list(map(A,t['mid']))
    lam=list(map(A,t['mu']))
    G=rows(tab,cut); assert len(lam)==len(G) and min(lam)>=0
    low=y[-1]-rhi*V[-1][-1].sqrt()
    assert low>0
    def support(z):return mulsum(y,z)+rhi*norm(z,V)
    def bound(t,dual):
        g=[A(0)]*len(y)
        g[1]=sig;g[-1]=-sig*t
        if dual:g=[v+mulsum(lam,c)for v,c in zip(g,zip(*G))]
        return t+sig*plus(support(g))/low
    a=cand[1]/cand[-1]
    h=bound(cut[1]/cut[-1],True)
    upper=bound(A(t['pure']),False)
    assert sig*(upper-h)>0 and sig*(h-a)>0
    return dict(ratio=[str(a),str(h)],logratio=[str(a.log()),str(h.log())],radial=str(upper),slack=str(min(v)))
def main():
    menu=json.loads((ROOT/'beam_menu.json').read_text(),parse_float=str)
    out={}
    for name,tab in menu.items():
        u,y,V=data(tab,name=='rounded')
        rlo,rhi=rad(len(y),A(tab['R']))
        f=outer(tab,u,y,V,rlo,rhi)
        a,b=[endpoint(tab,i,y,V,rlo,rhi)for i in tab['bounds']]
        span=u[-1]-u[0]
        f.update(endpoint_min=a,endpoint_max=b,

            radial_field=str((span*A(b['radial']).log()).sqrt()),
            growth_field=str((span*A(b['ratio'][1]).log()).sqrt()),
            single_min=[str(A(x)/A(tab['E']).sqrt())for x in a['logratio']])
        out[name]=f
    return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
