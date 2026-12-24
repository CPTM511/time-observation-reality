"""Continuum roots for 48 synthetic sound-speed histories.
Newton search and a separate contraction enclosure using analytically bounded quadrature.
"""
from flint import arb,arb_mat as Mat,ctx
from bao_proof import A,data,distance,ROOT,J
import json,sys
ctx.prec=256
n=48
m=A(21)/100;cs=A(2)/25;S=A(57)/2;r=3+3*cs
rule=[arb.legendre_p_root(n,j,weight=True) for j in range(n)]
def norm(a):return max(sum(abs(a[i,j]).upper() for j in range(a.ncols())) for i in range(a.nrows()))
def phi(P,X,s,x):return P+X*J(s,x)
def grid(L,R):
    d=1
    while (R-L)>A('.02')*d:d+=1
    hh=(R-L)/(2*d);assert hh>0 and hh<A('.0101')
    for k in range(d):
        t=L+(2*k+1)*hh
        for c,w in rule:yield t+c*hh,hh*w
def panel(L,R,P,X,s,curr,extra):
    ix=[0,1,2,3,4,5] if extra else curr
    assert X>0 and X<6*P and P>A('.999') and P<100
    assert 0<s<=6 and L>=0 and R<A('1.204')
    val=[A(0) for k in ix];dr=[A(0) for k in curr]
    for t,w in grid(L,R):
        p=phi(P,X,s,t-L);q=p.rsqrt()*w
        z=t.exp()
        w0=[q,q*z] # powers for the measured and future kernels
        while len(w0)<=max(ix):w0.append(w0[-1]*z)
        for j,k in enumerate(ix):val[j]+=w0[k]
        v=-A('.5')/p
        for j,k in enumerate(curr):dr[j]+=w0[k]*v
    # radius 0.05, panel ratio <=0.202. Each required integrand <10^5.
    err=arb(0,10**6*(R-L)*A('.202')**(2*n))
    return [v+err for v in val],[v+err for v in dr]
class Piece:
    def __init__(self,l,b):
        self.l=l;self.b=b;self.h=b-l
        self.P=1-m+m*(r*l).exp();self.X=m*r*(r*l).exp()
        self.target=1-m+m*(r*b).exp()
        self.base=panel(l,b,self.P,self.X,r,[],True)[0]
    def eval(self,sw,start,extra=False):
        d=len(sw)-2;curr=[1] if d==1 else list(range(d))
        xs=[self.l]+[self.l+self.h*v for v in sw]+[self.b]
        G=[A(start if i%2==0 else 9-start) for i in range(len(xs)-1)]
        P=[self.P];X=[self.X]
        vals=[];derivs=[]
        for l,b,s in zip(xs,xs[1:],G):
            assert l<b
            v,w=panel(l,b,P[-1],X[-1],s,curr,extra)
            vals.append(v);derivs.append(w)
            P.append(phi(P[-1],X[-1],s,b-l));X.append(X[-1]*(s*(b-l)).exp())
        cuts=[(g-h)*self.h for g,h in zip(G,G[1:])]
        F=[sum((t-l)*(s-r) for l,t,s in zip(xs,xs[1:],G)),P[-1]-self.target]
        D=[cuts,[h*(P[-1]-p) for h,p in zip(cuts,P[1:-1])]]
        for j,k in enumerate(curr):
            h=k if extra else j
            F.append(sum(v[h] for v in vals)-self.base[k])
            D.append([cuts[i]*sum(-vals[y][h]/2-P[i+1]*derivs[y][j] for y in range(i+1,len(vals))) for i in range(len(cuts))])
        assert P[-1]<100 and X[-1]<6*P[-1]
        if extra:
            moments=[S*sum(w[j] for w in vals) for j in range(6)]
            mid=self.l+self.h/2;half=A(0)
            for i,(l,h) in enumerate(zip(xs,xs[1:])):
                if l>=mid:break
                assert not (h-mid).contains(0)
                if h<mid:half+=S*vals[i][1]
                else:half+=S*panel(l,mid,P[i],X[i],G[i],[],True)[0][1];break
            return Mat([[x] for x in F]),Mat(D),moments+[half]
        return Mat([[x] for x in F]),Mat(D)
    def certify(self,prop):
        p=[A(x) for x in prop['nodes']];start=prop['start'];n=len(p)
        for j in range(7):
            v,d=self.eval(p,start)
            step=d.mid().solve(v.mid())
            if norm(step)<A('1e-34'):break
            p=[(q-step[i,0]).mid() for i,q in enumerate(p)]
        r0=A('1e-24')
        C=d.mid().inv().mid()
        I=Mat([[int(i==k) for k in range(n)] for i in range(n)])
        box=[x+arb(0,r0) for x in p]
        w,D,mom=self.eval(box,start,True)
        K=norm(I-C*D);E=norm(C*v)
        assert K<1 and E+r0*K<r0,(K,E)
        assert all(w[j,0].contains(0) for j in range(n))
        return dict(start=start,radius='1e-24',center=[x.str(50) for x in p],
            K=K.str(10),E=E.str(10),image=(E+r0*K).str(10),moments=[x.str(25) for x in mom]),mom
def at_point(cell,proposal,t):
    rad=A(proposal['radius'])
    start=proposal['start']
    nodes=[cell.l]+[cell.l+cell.h*(A(q)+arb(0,rad*2)) for q in proposal['center']]+[cell.b]
    P=cell.P;X=cell.X;M=A(0)
    for i,(l,r) in enumerate(zip(nodes,nodes[1:])):
        if l>t:break
        assert l<t and not one_ambiguous(r,t)
        h=r if r<t else t
        s=A(start if i%2==0 else 9-start)
        M+=S*panel(l,h,P,X,s,[],True)[0][1]
        P=phi(P,X,s,h-l);X*=(s*(h-l)).exp()
        if h>=t:break
    return P,M
def one_ambiguous(a,b):return not(a<b or b<a)
def maximum(cell,pair):
    l=cell.l;r=cell.b
    def check(t):
        a,x=at_point(cell,pair[0],t);b,y=at_point(cell,pair[1],t)
        return b-a,x-y
    for j in range(40):
        t=(l+r)/2;e,m=check(t)
        if e>0:l=t
        elif e<0:r=t
        else:raise ArithmeticError('unresolved sign')
    assert check(l)[0]>0 and check(r)[0]<0
    # Both normalized profiles have P>=1. Bound change of the difference by S exp(u).
    x=check(l)[1]+arb(0,S*cell.b.exp()*(r-l))
    return dict(z=(l.union(r).exp()-1).str(13),max_gap=x.str(14))
def read(n):return json.loads((ROOT/n).read_text(),parse_float=str)
def main():
    b=read('bao_bounds_cert.json')['dec']
    u,y,V=data(b);f=read('bao_fluid.json')
    cells=[Piece(l,h) for l,h in zip([A(0),*u],u)]
    Y=[];D=A(0)
    for q in cells:
        D+=S*q.base[1]
        Y.extend([D,S*q.target.rsqrt()])
    loss=distance(Y,y,V)**2
    assert loss<A(b['R'])**2
    out=dict(dist2=str(loss),mean=list(map(str,Y)),base=[[str(S*v) for v in t.base] for t in cells])
    for key in ['1','2','3','4']:
        result=[];R=[]
        for j,cell in enumerate(cells):
            obs,mom=zip(*(cell.certify(p) for p in f[key][j]))
            result.append(obs)
            R.append([v-t for v,t in zip(mom[1],mom[0])])
        d=int(key)
        eq=[1] if d==1 else list(range(d))
        for row in R:
            for i in range(6):
                if i in eq:assert row[i].contains(0) and abs(row[i])<A('1e-17')
                else:assert row[i]*(-1)**sum(k<i for k in eq)<0
        net=[sum(q) for q in zip(*R)]
        span=[sum(q) for q in zip(*R[1:])]
        out[key]=dict(cells=result,diff=[[v.str(16) for v in row] for row in R],full=[x.str(18) for x in net],span=[x.str(18) for x in span])
        if key=='1':out[key]['optimum']=[maximum(c,w) for c,w in zip(cells,result)]
        print(key,out[key]['full'],file=sys.stderr,flush=True)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
