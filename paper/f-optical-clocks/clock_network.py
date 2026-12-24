"""Exact simple paths and cycles. Units 0.01e-19 in rational inputs and 
witnesses, 1e-19 in outputs unless indicated. No independence presupposed."""
from fractions import Fraction as Q
from itertools import combinations,permutations
import numpy as np
from clock_io import C,G_W,require,write
from wisconsin_pair import PAIRS
V=(1,2,3,4,5)
E={(i,j):(v,u) for i,j,v,u in PAIRS}
E.update({(j,i):(-v,u)for i,j,v,u in PAIRS})
def routes(i,j):
    mid=[k for k in V if k!=i and k!=j]
    for n in range(len(mid)+1):
        for s in permutations(mid,n):yield(i,*s,j)
def cycles():
    for n in range(3,6):
        for s in combinations(V,n):
            for mid in permutations(s[1:]):
                if mid[0]<mid[-1]:yield(s[0],*mid,s[0])
def total(P):
    return tuple(map(sum,zip(*(E[k]for k in zip(P,P[1:])))))
def label(P):return '-'.join(map(str,P))
def span(i,j,t):
    if i==j:return ((0,(i,)),(0,(i,)))
    data=[(total(P),P)for P in routes(i,j)]
    return max((v-u*t,P)for (v,u),P in data),min((v+u*t,P)for (v,u),P in data)
def full(j,t,sign):
    # sign +1: maximize x_i-x_j simultaneously. -1: minimize these contrasts.
    x={k:span(k,j,t)[sign==1][0]for k in V}
    require(all(abs(x[i]-x[l]-v)<=t*u for i,l,v,u in PAIRS),'witness')
    return x
def array():
    r=np.array(PAIRS);i,j=r[:,:2].T
    a=np.eye(5)
    return a[i-1]-a[j-1],r[:,2]/100,r[:,3]/100,(j-i)*.25
def details():
    rows=[]
    for P in cycles():
        d,u=total(P)
        rows.append(dict(length=len(P)-1,path=label(P),sum_y=d/100,sum_u=u/100,
                         ratio=str(Q(abs(d),u)),q=abs(d)/u))
    require(len(rows)==37,'simple cycles')
    rows.sort(key=lambda a:-a['q'])
    write('cycles',rows)
    qmin=Q(rows[0]['ratio'])
    print('worst',rows[0])
    g=Q(9803*10**14,C*C) # gradient in 1e-19 / cm
    require(abs(float(g)-G_W)<1e-13,'unit consistency')
    qgr=max((abs(v-25*(j-i)*g)/u,(i,j))for i,j,v,u in PAIRS)
    q0=max((Q(v,u),(i,j))for i,j,v,u in PAIRS)
    print('q_gr, q_0',[(float(q),e)for q,e in (qgr,q0)])
    pairs=[]
    for i,j,v,u in PAIRS:
        paths=[(total(P),P)for P in routes(i,j)]
        rev,w=max((Q(d,s),P)for (d,s),P in paths)
        dist,path=min((s,P)for (d,s),P in paths)
        pairs.append(dict(edge=label((i,j)),q_reversal=str(max(rev,qmin)),q=float(max(rev,qmin)),witness=label(w),
            robust_rmse=dist/100,route=label(path)))
    write('ordering',pairs)
    qt=min(Q(p['q_reversal'])for p in pairs)
    print('q min/reversal',qmin,qt,min(pairs,key=lambda p:p['q']))
    # Common slope with nominal known spacing: intersection of ten intervals.
    segs=[(Q(v,25*(j-i)),Q(u,25*(j-i)),(i,j))for i,j,v,u in PAIRS]
    qline,e1,e2=max(((d-b)/(u+s),e,h) for d,u,e in segs for b,s,h in segs)
    print('equidistant min',float(qline),e1,e2)
    spans=[];proof=[];slopes=[]
    for t in sorted({qmin,Q(1,2),qline,qgr[0],Q(1),qt,Q(2),q0[0]}):
        left=max(d-u*t for d,u,_ in segs)
        right=min(d+u*t for d,u,_ in segs)
        slopes.append(dict(q=float(t),exact=t,feasible=int(left<=right),low=float(left)if left<=right else None,
                high=float(right)if left<=right else None,includes_GR=int(left<=g<=right),includes_flat=int(left<=0<=right)))
        for i,j,v,u in PAIRS:
            (l,P),(r,W)=span(i,j,t)
            require(l<=r,'path bounds nonempty')
            spans.append(dict(q=float(t),exact=t,edge=label((i,j)),low=float(l/100),high=float(r/100),lo_path=label(P),hi_path=label(W)))
        for j in V:
            for sign in (-1,1):
                x=full(j,t,sign)
                proof.append(dict(q=t,anchor=j,sign=sign,**{'x%d_1e21'%k:v for k,v in x.items()}))
    write('slope_bounds',slopes)
    write('rate_bounds',spans)
    write('witness',proof)
    B,y,u,h=array()
    x=np.linalg.lstsq(B[:,:-1]/u[:,None],y/u,rcond=None)[0]
    w=h/u**2/(h@(h/u**2))
    print('nominal potential',x,'slope, diag, worst',w@y,np.linalg.norm(w*u),abs(w)@u)
    require(qmin==Q(302,891)and qt==Q(204,196),'exact boundaries')
if __name__=='__main__':details()
