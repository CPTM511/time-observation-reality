"""Check continuous age/ruler bounds with ball arithmetic; no scipy/numpy or solvers.
Contract: the decimal entries of cc_weights are the fixed observation models.
"""
from bao_proof import A,J,at,one,zero,mulsum,norm2,distance,data,reverse,penalty,coverage,ROOT,arb
import bisect,json
def load(f):
    return json.loads((ROOT/f).read_text(),parse_float=str)
def cdf(r,k):
    if k%2==0:return coverage(r,k)
    x=r*r/2
    p=x.sqrt().erf();w=2*x.sqrt()*(-x).exp()/arb.pi().sqrt()
    for i in range(1,k,2):p-=w;w*=2*x/(i+2)
    return p
class Window:
    def __init__(self,base,q):
        self.u,self.y,self.V=base
        self.uk=[at(z) for z in q['knots']]
        self.H=[list(map(A,row)) for row in q['height']]
        self.m=list(map(A,q['ages']))
        self.sd=list(map(A,q['sigmas']))
        self.nodes={float(z):z for z in [A(0),*self.u,*self.uk]}
        self.list=sorted(self.nodes)
        assert all(one(self.nodes[float(t)],t) for t in [A(0),*self.u,*self.uk])
        assert min(self.uk)>0 and max(self.uk)<self.u[-1]
        assert all(z>0 for z in self.sd)
        self.order={float(z):i for i,z in enumerate(self.u)}
        self.pos={float(z):i for i,z in enumerate(self.uk)}
        for h in self.H:
            assert min(h)>=0 and len(h)+1==len(self.uk)
            assert abs(mulsum(h,[r.exp()-l.exp() for l,r in zip(self.uk,self.uk[1:])])-1)<A('2e-13')
    def pieces(self,seq,a,b):
        pts=self.nodes.copy()
        ends=[]
        for t,s in seq:
            x=A(t) if t is not None else self.u[-1]
            j=bisect.bisect_left(self.list,float(x))
            for pt in self.list[max(j-1,0):j+1]:
                if abs(x-self.nodes[pt])<A('2e-14'):x=self.nodes[pt];break
            key=float(x)
            if key in pts:assert one(pts[key],x)
            pts[key]=x
            slope=A(s)
            assert (one(slope,a) or slope>a) and (one(slope,b) or slope<b)
            assert key>=0 and (not ends or ends[-1][0]<=key)
            ends.append((key,slope))
        assert ends[-1][0]==self.list[-1]
        cur=0;node=0;k=-1;l=A(0)
        for key in sorted(pts)[1:]:
            r=pts[key];assert r>l
            while ends[cur][0]<key:cur+=1
            hit=self.order.get(key)
            heights=tuple(h[k] if 0<=k<len(h) else A(0) for h in self.H)
            yield l,r,ends[cur][1],node,heights,hit
            if hit is not None:assert node==hit;node+=1
            if key in self.pos:k=self.pos[key]
            l=r
    def forward(self,a,b,seq):
        Z=[A(0) for _ in self.m];Y=[];P=A(1);D=T=A(0)
        for l,r,s,i,h,j in self.pieces(seq,a,b):
            m=P*(-l).exp()*J(s-1,r-l)
            if i:T+=m
            Z=[v+c*m for v,c in zip(Z,h)]
            D+=P*J(s,r-l)
            P*=(s*(r-l)).exp()
            if j is not None:Y.extend([D,P*(-r).exp()])
        assert len(Y)==len(self.y)
        return Y,Z,T
    def backward(self,a,b,seq,p,q,T,j0):
        K=rem=A(0)
        for l,r,s,i,h,j in reversed(list(self.pieces(seq,a,b))):
            if j is not None:K-=p[2*j+1]*(-r).exp()
            w=[(0,-sum(p[2*i::2])),(-1,(T if i else 0)-mulsum(q,h))]
            left=reverse(l,r,s,w,K)
            rem+=penalty(l,r,s,w,left,K,a,b)
            K=left
        return zero(K+j0+rem),rem
    def check(self,res):
        a,b=map(A,res['slopes']);mode=res['mode'];near=mode=='near';sign=res['sign']
        R,Rc,delta,fac,s=[A(res[k]) for k in ['Rb','Rc','bias','factor','s']]
        assert s>0 and fac>0 and delta>=0
        assert coverage(R,len(self.y))>A('.95')
        assert cdf(Rc,len(self.m))>A('.95')
        j0,T,S=[A(sign*int(mode==k)) for k in ['F0','time','scale']]
        sc=[t*fac for t in self.sd]
        Y=[A(0) for t in self.y];Z=[A(0) for t in self.m];reward=S*s
        for w,seq in res['mixture']:
            w=A(w);assert w>0
            yy,zz,t=self.forward(a,b,seq)
            Y=[v+w*e for v,e in zip(Y,yy)]
            Z=[v+w*e for v,e in zip(Z,zz)]
            reward+=w*(j0+T*t)
        db=distance([v/s for v in Y],self.y,self.V)
        dc=sum((zero(abs(x-y)-delta)/e)**2 for x,y,e in zip(Z,self.m,sc)).sqrt()
        assert db<R and (near or dc<Rc)
        assert abs(db-A(res['dist_b']))<A('1e-8')
        assert abs(dc-A(res['dist_c']))<A('1e-8')
        p=list(map(A,res['priceB']));q=list(map(A,res['priceC']))
        assert len(p)==len(Y) and len(q)==len(Z)
        B,rem=self.backward(a,b,res['control'],p,q,T,j0)
        E=zero(S+mulsum(p,self.y)+R*norm2(p,self.V).sqrt())
        floor=self.forward(a,b,[[None,a]])[1]
        assert min(floor)>0
        fcap=min((m+delta+(dc if near else Rc)*d)/l for m,d,l in zip(self.m,sc,floor))
        scap=fcap*J(b,self.u[0])/(self.y[0]-R*self.V[0][0].sqrt())
        assert scap>0 and fcap>0
        t=mulsum(q,self.m)+delta*sum(map(abs,q))+B*fcap+E*scap
        n=sum((x*y)**2 for x,y in zip(q,sc)).sqrt()
        if near:
            inner=dc
            outer=(-t/n).max(A(0)).lower() if n>0 else A(0)
            gap=inner-outer
            assert inner<Rc or outer>Rc
        else:
            inner=reward;outer=t+Rc*n;gap=outer-inner
        assert abs(inner-A(res['inside']))<A('1e-8')
        assert gap>=0 and gap<A('3e-6')
        return dict(mode=mode,sign=sign,inside=str(inner),outside=str(outer),width=float(gap.upper()),
            leftover_sign=float((fcap*rem).upper()),Bslack=float(R-db),Cslack=float(Rc-dc))
def main():
    base=data(load('bao_bounds_cert.json')['dec'])
    configs={k:Window(base,v) for k,v in load('cc_weights.json').items()}
    out={}
    for name,batch in load('cc_results_cert.json').items():
        out[name]=[configs[v['config']].check(v) for v in batch]
        assert len(out[name])==(7 if out[name][0]['Cslack']>0 else 1)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
