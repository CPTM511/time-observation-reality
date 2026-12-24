"""Non-asymptotic forward check of edge constructions. Synthetic, not a new use of sky data.
Compute changes with respect to the limiting homogeneous background before subtraction."""
import numpy as np,json,sys
from scipy.integrate import solve_ivp,quad
from math import exp, log, log1p, sqrt,expm1,copysign
from numpy.polynomial.legendre import leggauss
from beam_limit import bg
from beam_band import data_vector
from bisect import bisect_right
from scipy.optimize import brentq
def numbers(tr):
    u,c=tr['point'];z=np.array(tr['z']);w=tr.get('half',0)
    y=np.array(tr['mean']);V=np.array(tr['cov'])
    pre=data_vector(u,c,z,w) if w else bg(u,c,z)
    h=np.linalg.solve(V,pre-y)
    return u/1.e6,c/1.e6,z,w,V,h
def state(y,t):return float(y.sol(t)[0])
class Law:
    def __init__(self,tr):
        m,c,z,w,V,h=numbers(tr)
        self.m=m;self.c=c;self.x=np.log1p(z);q=self.x
        self.w=w;self.V=V;self.h=h
        self.l=q+log1p(-w);self.r=q+log1p(w)
        tail=self.r[-1];self.tail=tail
        self.u=a=q[0];self.v=b=q[-1]
        self.a0=g=sum(h[::2])*self.Y(0.)
        self.p0=g+sum((h@(data_vector(m*1.e6+1.e-12j,c*1.e6,z,w) if w else bg(m*1.e6+1.e-12j,c*1.e6,z))).imag*1.e12*m*1.e6 for _ in [0])
        self.gT=-h[-1]*self.Y(tail)/(2*w*(1+z[-1])) if w else None
        blocks=[]
        cur=0.;prev=0.
        def move(x,A,B):
            nonlocal cur,prev
            def rhs(t,p):return 2*self.D(t)*p+(A+B*exp(t))*self.Y(t)
            s=solve_ivp(rhs,(prev,x),[cur],method='DOP853',rtol=4.e-14,atol=1.e-11,dense_output=True)
            assert s.success
            blocks.append((prev,x,s))
            cur=state(s,x);prev=x
        for i,(l,r,t) in enumerate(zip(self.l,self.r,q)):
            move(l,sum(h[2*i::2]),0)
            if w:
                width=(1+z[i])*2*w
                move(r,sum(h[2*i+2::2])+(h[2*i]*exp(r)+h[2*i+1])/width,-h[2*i]/width)
            else:cur+=h[2*i+1]*self.y(t)
        self.residue=cur
        assert abs(cur)<2.e-6
        self.blocks=blocks
        self.starts=[t[0]for t in blocks]
        self.J=sum(quad(lambda x:1/state(d,x),max(l,a),min(r,b),epsabs=1.e-14)[0]for l,r,d in blocks if l<b and r>a)
        self.P=((self.p0**2/self.a0+self.gT)/4 if w else
               sum(abs(f)*self.y(t)*sqrt(3-2*self.D(t)) for t,f in zip(q,h[1::2])))
        self.K=sqrt(self.J*self.P)
    def y(self,x):return 1/sqrt(self.m*exp(3*x)+self.c)
    def Y(self,x):return exp(x)*self.y(x)
    def D(self,x):return 1.5*self.m*exp(3*x)*self.y(x)**2
    def weight(self,x):return state(self.blocks[bisect_right(self.starts,x)-1][2],x)
def calc(B,alpha,portion,sign,precision):
    w=B.w
    # separate true changes instead of subtracting two large chi squares
    if precision==0:
        tol=8.e-10;order=10
    else:
        tol=5.e-12;order=20
    nu,weights=leggauss(order)
    delta=(alpha**2*log(1/alpha) if w else alpha)
    core=sqrt(portion*delta*B.P/B.J)
    a,b=B.u,B.v;T=B.tail
    s=alpha**1.25
    stop=T+max(1.e-6,2.e1*alpha)
    cut={0.,*B.starts,*B.l,*B.r,a,b,T,stop}
    if w:
        # The extremizing receiver at each end. Avoid a singular derivative at the vertex.
        last=T-b
        first=min(a*.5,.15)
        cut.add(first)
        cut.add(brentq(lambda x:.9*sqrt(3-2*B.D(x))*x-.5*alpha*B.p0/B.a0,0.,first,xtol=1.e-26))
        offcap=brentq(lambda d:.9*sqrt(3-2*B.D(T-d))*d-.5*alpha,0.,last,xtol=1.e-26)
        cut.add(T-offcap)
        for i in range(90):
            d=alpha*2**i/10
            if d<first:cut.add(d)
            if d<last:cut.add(T-d)
            if d<stop-T:cut.add(T+d)
            if d>=max(first,last,stop-T):break
    else:
        for t in B.x:cut.update([t-s,t+s])
    edges=sorted(cut)
    def laws(l,r):
        mid=.5*(l+r)
        if w and mid<first:
            return lambda t:(min(.9*sqrt(3-2*B.D(t)),.5*alpha*B.p0/B.a0/max(t,1.e-90)),-sign)
        if w and b<mid:
            return lambda t:(min(.9*sqrt(3-2*B.D(t)),.5*alpha/max(T-t,1.e-90)),sign)
        if not w:
            for x,h in zip(B.x,B.h[1::2]):
                if abs(mid-x)<s:
                    direction=-copysign(1.,h)*sign
                    return lambda t:(.98*sqrt(3-2*B.D(t)),direction)
        if a<mid<b:
            q=B.blocks[bisect_right(B.starts,mid)-1][2]
            return lambda t:(core/state(q,t),1.)
        return lambda t:(0.,0.)
    # at x=a fix C=C_b, ell is shifted so ell(0)=0, M likewise
    class Segment:
        def __init__(self,t0,width,model):
            self.model=model
            self.sol=lambda t:model.sol((t-t0)/width)
    chunks=[None]*(len(edges)-1)
    floor=4
    center=edges.index(a)
    for direction in [-1,1]:
        init=np.zeros(3)
        for j in (range(center,len(edges)-1) if direction==1 else range(center-1,-1,-1)):
            l,r=edges[j],edges[j+1];gas=laws(l,r)
            def ode(q,u):
                t=l+(r-l)*q
                db,ell,M=u
                k,v=gas(t);y=B.y(t)
                if w and b<(l+r)/2<T and T-(l+r)/2>offcap:
                    k=.5*alpha/((T-l)*(1-q)+(T-r)*q)
                return (r-l)*np.array([2*k*k*(1/(y*y)+db),alpha*v*k,B.Y(t)*expm1(-.5*log1p(db*y*y))])
            x0,x1=(0,1)if direction==1 else(1,0)
            scale=max(alpha**2,delta)
            sol=solve_ivp(ode,(x0,x1),init,dense_output=True,method='DOP853',rtol=tol,
                  atol=np.array([.0001*scale,.01*max(alpha**2,alpha*sqrt(delta)),.01*scale])*tol)
            assert sol.success,(sol.message,l,r,w,alpha,portion,precision)
            chunks[j]=(Segment(l,r-l,sol),gas)
            init=sol.y[:,-1]
            for xx in [l,(l+r)*.5,r]:
                k=gas(xx)[0];db=chunks[j][0].sol(xx)[0]
                floor=min(floor,3-2*B.D(xx)/(1+db*B.y(xx)**2)-k*k)
    _,off,base=chunks[0][0].sol(0.)
    def state0(x):
        s,g=chunks[min(len(chunks)-1,bisect_right(edges,x)-1)]
        v=s.sol(x)
        return v[0],v[1]-off,v[2]-base,g(x)
    def point(t):
        e=state0(t)[1]
        for i in range(6):
            e1=state0(t+e)[1]
            if abs(e1-e)<2.e-14*abs(e):break
            e=e1
        x=t+e;db,ee,mv,(k,direc)=state0(x)
        assert abs(e-ee)<1.e-13*max(1.e-25,abs(e))+1.e-28,(e,ee)
        dy=B.y(t)*expm1(e-log1p(-alpha*k*direc)-.5*log1p((db+B.m*exp(3*t)*expm1(3*e))*B.y(t)**2))
        # interval from t to x in unperturbed M
        e0=e/2
        extra=e0*sum(j*B.Y(t+e0*(1+i))for i,j in zip(nu,weights))
        return mv+extra,dy,ee
    pred=[]; drift=abs(point(b)[2]-point(a)[2])
    center_edges=sorted(e-state0(e)[1]for e in edges)
    for x,l,r in zip(B.x,B.l,B.r):
        if w:
            grid=[l]+[e for e in center_edges if l+1.e-14<e<r-1.e-14]+[r]
            term=0
            for j,k in zip(grid,grid[1:]):
                m,h=(j+k)/2,(k-j)/2
                term+=h*sum(p*exp(m+h*u)*point(m+h*u)[0] for u,p in zip(nu,weights))
            width=exp(x)*2*w
            pred.extend([term/width,(point(r)[0]-point(l)[0])/width])
        else:pred.extend(point(x)[:2])
    dv=np.array(pred)
    verdict=(B.h@dv+.5*dv@np.linalg.solve(B.V,dv))/(B.P*delta)
    return dict(relative_budget=verdict,change=dv.tolist(),L=drift,leading=alpha*sqrt(delta)*B.K,normalized=drift/(alpha*sqrt(delta)*B.K),floor_sampled=floor)
def tests():
    rows=[]
    for tr in [json.load(open('beam_limit.json')),json.load(open('beam_band.json'))[1]]:
        b=Law(tr)
        for a in [1.e-4,1.e-6,1.e-8,1.e-10]:
            for portion,direction in [(.60,1),(1.20,1),(.60,-1)]:
                v=calc(b,a,portion,direction,0)
                w=calc(b,a,portion,direction,1)
                rows.append(dict(half=b.w,alpha=a,portion=portion,direction=direction,J=b.J,P=b.P,
                    fine=w,coarse=v,delta_max=max(abs(v[k]-w[k])for k in ['relative_budget','normalized'])))
    return rows
if __name__=='__main__':print(json.dumps(tests(),indent=2))
