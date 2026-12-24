"""Independent real-ball audit. Reconstruct all four flat spacetime embeddings
using rapidities or intersections, never the rounded output spacetime coordinates.
No experimental data. Requires python-flint.
"""
import json,itertools
from pathlib import Path
from flint import ctx,arb as R
ctx.prec=384
root=Path(__file__).resolve().parent
def load(n):return json.loads((root/n).read_text())
t=load('bridge_exact.json')
w=load('vacuum_7.json')
a,d=t['endpoints']
def divide(x,s):return [R(j)/s for j in x]
Y=load('dimension_order.json')['P6']['coords']
A=Y[a];D=Y[d]
p={f'A{k+1}':divide(u,w['units']) for k,u in enumerate(w['anchors'])}
for k,u in w['witnesses'].items():
    word=''.join(str(j+1) for j in range(6) if int(k)&(1<<j))
    p['S'+(word or 'empty')]=divide(u,w['units'])
for k,u in t['extra_points'].items():p[k]=divide(u,t['wave_extra_units'])
assert len(p)==66
timed=set(map(tuple,t['ordered_pairs']))
def flat(s,z):
    u,*v=[k-l for k,l in zip(z,s)]
    return u,u*u-sum(x*x for x in v)
def wave(s,z):
    u,v,x,y=[k-l for k,l in zip(z,s)]
    if not u>0 and not u<0:
        assert abs(u)<R('1e-100') and x*x+y*y>0
        return u,R(-1)
    # Work in affine null coordinate U=u^5/5, inverse transverse metric
    # integrals are du and d(u^7). All six wave times independent of order checks.
    return u,(z[0]**5-s[0]**5)/5*(v-x*x/u-y*y/(z[0]**7-s[0]**7))
def table(x,fun):
    edges={};spacelike=0
    for i,j in itertools.combinations(x,2):
        u,q=fun(x[i],x[j])
        if q>0:
            assert u>0 or u<0
            edges[(i,j) if u>0 else (j,i)]=q.sqrt()
        else:assert q<0;spacelike+=1
    assert spacelike==1954 and set(edges)==timed
    names={'a':a,'b':'B','c':'C','d':d}
    return {i+j:edges[names[i],names[j]] for i,j in itertools.combinations(names,2)}
def mult(x,y):return [u*y for u in x]
def plus(x,y):return [u+v for u,v in zip(x,y)]
def sub(x,y):return [u-v for u,v in zip(x,y)]
def pull(v):
    direction=divide([-8,-4,5,-4],11)
    T,*z=sub(D,A);F=R(21)
    unit=sum(a*b for a,b in zip(z,direction))
    W=[unit]+plus(mult(direction,F),mult(z,unit/(T+F)))
    return plus(mult(sub(D,A),sum(v)/2),mult(W,(v[0]-v[1])/2))
def triangle(t,left,right,swap=False):
    # Intermediate event in a triangle with endpoints (0,0), (1,1).
    t1=(t*t+left*left-right*right)/(2*t*t)
    d1=((t1-left/t)*(t1+left/t)).sqrt()
    pair=[t1+d1,t1-d1]
    return pair[::-1] if swap else pair
def mul2(x,y):return [u*v for u,v in zip(x,y)]
def flat_table(t,k):
    # Intersect pairs of future/past hyperbolae, then transform the
    # triangle configuration to the chosen timelike edge. Distances, not squares.
    ab,bc,cd,ac,bd,ad=[t[j] for j in ('ab','bc','cd','ac','bd','ad')]
    one=[R(1),R(1)]
    if k!='ad':
        if k!='bd':b=triangle(ad,ab,bd)
        if k!='ac':c=triangle(ad,ac,cd)
        if k=='bd':b=mul2(c,triangle(ac,ab,bc))
        if k=='ac':c=plus(b,mul2(sub(one,b),triangle(bd,bc,cd)))
    else:
        co1=(ac*ac-ab*ab-bc*bc)/(2*ab*bc)
        co2=(bd*bd-bc*bc-cd*cd)/(2*bc*cd)
        def boost(t,theta):return [t*theta.exp(),t*(-theta).exp()]
        b=boost(ab,co1.acosh())
        c=plus(b,[bc,bc]);w=plus(c,boost(cd,-co2.acosh()))
        ad=(w[0]*w[1]).sqrt()
        b=[u/v for u,v in zip(b,w)];c=[u/v for u,v in zip(c,w)]
    g={j:x for j,x in Y.items()}
    for j,x in [('B',b),('C',c)]:g[j]=plus(A,pull(x))
    return {j:mult(x,ad/21) for j,x in g.items()}
def main():
    v=table(p,wave)
    for k,x in v.items():
        s,r=map(int,t['tau_squared_exact'][k].split('/'))
        assert abs(x*x-R(s)/r)<R('1e-95')
    checks={}
    for k in ('ad','bc','bd','ac'):
        vals=table(flat_table(v,k),flat)
        for label,value in vals.items():
            if label==k:assert abs(value-v[label])>R('1e-4')
            else:assert abs(value-v[label])<R('1e-70')
        checks[k]=str(vals[k])
    R0=v['ad']*v['bc']/(v['ac']*v['bd'])
    eps=(R0.sqrt()-1)/(R0.sqrt()+1)
    for z,k in [(R0,'ratio'),(eps,'relative_error_infimum')]:
        l,r=map(R,t[k]);assert l<z and z<r
    print(json.dumps(dict(note='synthetic 384-bit ball audit, 2145 pairs in each configuration',
        flat_omitted_values=checks,verified_other_absolute_time_error_below='1e-70',
        ratio=str(R0),eps=str(eps)),indent=2))
if __name__=='__main__':main()
