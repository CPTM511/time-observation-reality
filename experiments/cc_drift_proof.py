"""Check the sharp two-group common-drift budget with interval arithmetic."""
from cc_proof import *
def det(u,v):return u[0]*v[1]-u[1]*v[0]
def check(self,v):
    a,b=map(A,v['slopes']);R=A(v['Rb']);s=A(v['s'])
    assert s>0 and coverage(R,len(self.y))>A('.95') and len(self.H)==2
    Y=[A(0)]*len(self.y);Z=[A(0),A(0)]
    for w,t in v['mixture']:
        w=A(w);assert w>0
        y,z,_=self.forward(a,b,t)
        Y=[x+w*u for x,u in zip(Y,y)];Z=[x+w*u for x,u in zip(Z,z)]
    db=distance([y/s for y in Y],self.y,self.V)
    assert db<R
    H,G=self.H
    dz=[h.exp()-l.exp() for l,h in zip(self.uk,self.uk[1:])]
    B=[[x*u,y*u] for x,y,u in zip(H,G,dz) if x>0 or y>0] if v['common'] else [[A(1),A(0)],[A(0),A(1)]]
    margin=[sum(u[j] for u in B) for j in range(2)]
    overlap=mulsum(dz,[x.min(y) for x,y in zip(H,G)])
    # Gauge of a planar zonotope. All facets are normal to at least one generator.
    diff=[z-x for z,x in zip(Z,self.m)]
    delta=A(0)
    for i in B:
        denom=sum(abs(det(i,j)) for j in B)
        assert denom>0
        delta=delta.max(abs(det(i,diff))/denom)
    assert abs(delta-A(v['inside']))<A('1e-8')
    p=list(map(A,v['priceB']));q=list(map(A,v['priceC']))
    cap=min((t+delta.upper()*h)/w for t,h,w in zip(self.m,margin,self.forward(a,b,[[None,a]])[1]))
    scap=cap*J(b,self.u[0])/(self.y[0]-R*self.V[0][0].sqrt())
    assert cap>0 and scap>0
    eps,er=self.backward(a,b,v['control'],p,q,A(0),A(0))
    carry=zero(mulsum(p,self.y)+R*norm2(p,self.V).sqrt())
    low=(-mulsum(q,self.m)-eps*cap-carry*scap)/sum(abs(mulsum(q,x)) for x in B)
    gap=delta-low
    assert gap>=0 and gap<A('2.e-6')
    # Ratio and sharp monotone-only budget.
    x=y=ratio=A(0)
    for l,h,c,d in zip(self.uk,self.uk[1:],H,G):
        x+=c*(h-l);y+=d*(h-l)
        if x>0:ratio=ratio.max(y/x)
        else:assert y==0
    f=[-ratio,A(1)]
    val=mulsum(f,self.m)/sum(abs(mulsum(f,x)) for x in B)
    assert val>0 and abs(val-A(v['nec']['delta']))<A('1e-8')
    assert min(self.m)>0
    # Check the corrected slopes are positive even for arbitrary choices on exact-zero ties.
    move=[A(0),A(0)]
    for i in B:
        h=mulsum(f,i)
        sign=A(1) if h>0 else A(-1) if h<0 else arb(0,1)
        move=[t+w*sign for t,w in zip(move,i)]
    assert all(m-val*x>0 for m,x in zip(self.m,move))
    return dict(inner=str(delta),outer=str(low),gap=float(gap.upper()),overlap=float(overlap),kappa=float(ratio),nec=str(val))
def main():
    base=data(load('bao_bounds_cert.json')['dec'])
    weights=load('cc_weights.json')
    print(json.dumps({k:check(Window(base,weights[v['config']]),v) for k,v in load('cc_drift_cert.json').items()},indent=2))
if __name__=='__main__':main()
