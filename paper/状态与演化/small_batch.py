"""Independent primal, dual and control certificates. No linear solver needed."""
from extension import F,comb,dot,prod,save,encode,root
from itertools import permutations,combinations
from collections import Counter
import csv

def verify_thresholds():
    t=list(csv.DictReader((root/'boundaries.csv').open(encoding='utf8')))
    y=list(csv.DictReader((root/'primal.csv').open(encoding='utf8')))
    assert len(t)==len(y)==153
    checks=0
    for r,row in zip(t,y):
        N,k,lo,hi,den=[int(r[a]) for a in ('N','k','low','high','den')]
        assert [int(row[a]) for a in ('N','k','num','den')]==[N,k,lo,den] and hi==lo+1
        p=(1+F(lo,den))/2
        s=[int(x)for x in row['support'].split(';')]
        w=[F(x) for x in row['probabilities'].split(';')]
        assert min(w)>=0 and min(s)>=0 and max(s)<=N and sum(w)==1 and len(s)==len(w)
        # Stand-alone marginal probabilities for each labeled string among k sites
        for j in range(k+1):
            expect=2*F(1,2)**k-p**j*(1-p)**(k-j)
            test=sum(F(comb(X,j)*comb(N-X,k-j),comb(N,k)*comb(k,j))*m for X,m in zip(s,w))
            assert test==expect
            checks+=1
        # derive the infeasible polynomial directly, check each integer and evaluate
        zeros=[int(x)for x in r['witness_roots'].split(';')]
        assert len(zeros)==k
        vals=[prod(x-y for y in zeros) for x in range(N+1)]
        if min(vals)<0:vals=[-x for x in vals]
        assert min(vals)>=0 and max(vals)>0
        b=(1+F(hi,den))/2
        h=sum(comb(N,x)*v*(2*F(1,2)**N-b**x*(1-b)**(N-x)) for x,v in enumerate(vals))
        assert h<0
    print('independent marginal checks',checks)

def r(x,l,k=3,N=12):
    return F(comb(x,l)*comb(N-x,k-l),comb(N,k)*comb(k,l))

def sample_control():
    # j=1,2 conditional gates can be perfectly mimicked
    p=F(3,5);a=F(1,5)
    alt=[F(6,25),F(18,25),F(1,25)]
    for j in range(3):
        assert dot(alt,[r(x,j,2) for x in (4,5,6)])==F(1,2)-p**j*(1-p)**(2-j)
    def controls(x):
        return [F(comb(x,j-1),comb(12,j-1))-2*F(comb(x,j),comb(12,j))for j in (1,2,3)]
    target=[a*p**i for i in range(3)]
    rows=[]
    for x in range(13):
        S=controls(x)
        margin=F(11,3)-2*S[0]-55*S[2]
        assert margin==F((x+1)*(x-4)*(x-5),12)>=0
        rows.append([x,*S,margin])
    gap=(2*target[0]+55*target[2]-F(11,3))/57
    near=[dot([F(181,1425),F(1244,1425)],c) for c in zip(controls(4),controls(5))]
    assert gap==F(52,4275)==max(abs(e-f) for e,f in zip(target,near))
    print('conditional worst case',gap,near)
    save('conditional12.csv','x S1 S2 S3 slack',rows)

    # All three-body controls in units of the single spin gap. Output labels
    # are numbers of pluses. Equal labels are assigned in increasing order.
    j=(0,1,1,1,2,2,2,3)
    choices=[(1,1,1,2,2,2,3,0),(2,1,2,2,0,1,1,3),(1,2,2,2,0,1,1,3)]
    weights=[F(422,627),-F(139,627),-F(2,19)]
    assert sum(map(abs,weights))==1
    def vector(P):
        assert Counter(P)==Counter(j)
        return [sum(i-h for i,h in zip(j,P) if i==v)for v in range(4)]
    def discrepancy(x):
        return [r(x,i)+p**i*(1-p)**(3-i) for i in range(4)]
    v=[vector(P) for P in choices]
    row=[dot(weights,t) for t in zip(*v)]
    print('weighted controls',row)
    m=F(28,1045)
    rows=[]
    for x in range(13):
        d=discrepancy(x)
        cmp=dot(row,d)
        assert cmp==m+F(2*x*(x-4)*(x-5),627)>=m
        rows.append([x,*[dot(d,u)for u in v],cmp,cmp-m])
    save('optimal12.csv','x diff_1 diff_2 diff_3 contrast slack',rows)
    q=[F(62,2375),F(33,475),F(2148,2375)]
    assert sum(q)==1
    d=[dot(q,c) for c in zip(*[discrepancy(x) for x in [0,4,5]])]
    print('per string',d)
    costs=[dot(vector(P),d) for P in set(permutations(j))]
    assert max(costs)==m and min(costs)==-m
    print('all permutation outputs',len(costs),'worst-case discrepancy',m)

if __name__=='__main__':
    verify_thresholds()
    sample_control()
