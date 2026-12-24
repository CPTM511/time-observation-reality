"""No optimizer. Exact fractional half widths in z. Pointwise cost functional as before."""
from bao_proof import *
def proof(base,H,witness):
    u,y,V=base
    measures=[]
    for t in u:
        d=t.exp()*H;low=t.exp()-d;high=t.exp()+d
        l=low.log();r=high.log()
        assert l>0
        measures.extend([[(A(0),l,0,A(1)),(l,r,0,high/(2*d)),(l,r,1,-1/(2*d))],[(l,r,0,1/(2*d))]])
    end=[r];a,b=map(A,witness['slopes'])
    terms=[(at(l),at(h),j,A(v)) for l,h,j,v in witness['terms']]
    Y=[A(0) for t in y];T=A(0)
    for w,seq in witness['mixture']:
        w=A(w);assert w>0
        T+=w*forward(end,terms,seq,a,b)[1]
        for j,q in enumerate(measures):
            Y[j]+=w*forward(end,q,seq,a,b)[1]
    d=distance(Y,y,V)
    p=list(map(A,witness['price']))
    allcost=terms+[(l,r,k,-s*v) for s,row in zip(p,measures) for l,r,k,v in row]
    eps,_,rem=backward(end,allcost,[A(0),A(0)],witness['control'],a,b)
    near=witness['kind']=='closest'
    R=d if near else A(witness['radius'])
    if not near:assert d<R and coverage(R,len(y))>A('.95')
    cap=(y[0]+R*V[0][0].sqrt())/J(a,measures[0][0][1])
    val=mulsum(y,p)+eps*cap
    n=norm2(p,V).sqrt()
    inside=d if near else T
    outside=-val/n if near else val+n*R
    gap=inside-outside if near else outside-inside
    assert abs(inside-A(witness['inner']))<A('1e-8')
    assert gap>=0 and gap<A('.00001'),(H,inside,outside,gap,rem,witness['gap'])
    return dict(inside=str(inside),outside=str(outside),gap=float(gap.upper()),d=float(d))
def main():
    out={}
    for row in json.loads((ROOT/'bao_window_cert.json').read_text(),parse_float=str):
        c=data(row);h=A(row['half'])
        out[row['half']]=[proof(c,h,q) for q in [row['nearest'],*row['span'],*row['full']]]
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
