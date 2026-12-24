"""Independent finite linear programs over unknown path measures and
report maps. They are not needed for the envelope construction."""
from envelope import *
from panel import save
from random import Random
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def make_lp(weights,groups,eta,candidate,penalty):
    # Unknowns are latent masses and joint masses (setting,state,output).
    # No trimming, slope or optimal allocation rule is supplied to this LP.
    grid=set(candidate)|{F(i,8)for i in range(9)}
    has_end=penalty!='kl'
    if not has_end:grid.discard(O)
    x=sorted(grid|{-v for v in grid})
    ix=0;costs=[];eq=[];er=[];lt=[];lr=[]
    total={}
    def price(s):
        s=abs(s)
        if penalty=='tv':return s
        if penalty=='quad':return s*s
        if penalty=='kl':return 2*s*atanh(s)
        if penalty=='call':return max(0,s-.4)
        if not s:return 0.
        if s==1:return 1.
        return ((1+s)*log(1+s)+(1-s)*log(1-s))/(2*log(2))
    for w,group in zip(weights,groups):
        z=ix;ix+=len(x)
        for i,t in enumerate(x):
            costs.append(float(w)*price(float(t)))
            total[z+i]=float(w)
            if t>0:eq.append({z+i:1,z+len(x)-1-i:-1});er.append(0.)
        for p,q in group:
            m=len(p)
            for i,t in enumerate(x):
                eq.append({z+i:-1.,**{ix+i*m+j:1. for j in range(m)}});er.append(0.)
            for j in range(m):
                for y,b in [(1,p[j]),(-1,q[j])]:
                    lt.append({ix+i*m+j:float(1+y*t)for i,t in enumerate(x)});lr.append(float(b))
            ix+=m*len(x);costs+=[0.]*(m*len(x))
    eq.append(total);er.append(float(1-eta))
    def sparse(L):
        rr,cc,v=zip(*[(i,j,b)for i,row in enumerate(L)for j,b in row.items()])
        return coo_matrix((v,(rr,cc)),shape=(len(L),ix)).tocsr()
    result=linprog(costs,A_ub=sparse(lt),b_ub=lr,A_eq=sparse(eq),b_eq=er,
                   method='highs',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    if result.status==2:return inf
    if not result.success:raise RuntimeError(result.message)
    assert min(result.x)>-1.e-7
    return result.fun
def trial(seed,groups,weights,eta):
    curves=list(map(sym,groups))
    J,cut,values=optimal(weights,curves,eta)
    best=atoms(J,1-eta)
    for group,H,e in zip(groups,curves,values):
        if e>=1:continue
        W=trim_all(group,e)
        check=sym(W)
        expect=[(t,a/(1-e))for t,a in residual(H,e)]
        assert expect==check,(expect,check)
        for t in [F(i,20)for i in range(21)]:
            y=max(sum(max(Z,p*(1-t)-q*(1+t))for p,q in zip(*arm[::u]))for arm in W for u in [1,-1])
            assert y==eval_pts(check,t)
    dt,j,k=moments(best)
    costs=dict(tv=dt,quad=float(sum(v*a*a for a,v in best.items())),js=j,kl=k,call=float(evaluate(best,F(2,5))))
    # Endpoints forced in any representation imply infeasibility without
    # those endpoints. Arbitrarily large finite KL is not treated as infinity.
    for target,val in costs.items():
        v=make_lp(weights,groups,eta,best,target)
        err=0. if v==val else abs(v-val)
        assert err<1.e-7,(seed,target,val,v,err)
        yield [seed,len(groups),sum(map(len,groups)),float(eta),float(cut),len(best),target,val,v,err]
def randgroup(rng,n):
    def pair():
        m=rng.randint(2,5)
        return [norm([rng.randint(0,10)for _ in range(m-1)]+[rng.randint(1,9)])for _ in range(2)]
    return [tuple(pair())for _ in range(n)]
def main():
    rng=Random(20261223);rows=[]
    for i in range(90):
        ng=1+i%3
        w=norm([rng.randint(1,5)for _ in range(ng)])
        groups=[randgroup(rng,rng.randint(1,4))for _ in range(ng)]
        eta=F([0,1,5,14,27,40,48,70,95][i//10],100)
        rows.extend(trial(i,groups,w,eta))
    for i in range(11):
        a=simple(O,Z)+simple(Z,O)
        b=simple(F(1,2),F(1,2))
        c=simple(F(1,5),F(4,5))
        groups=[a,b,c];w=norm([1,1,1])
        rows.extend(trial(i+90,groups,w,F(i,11)))
    print('LP',len(rows),'max',max(x[-1]for x in rows),'infinite',sum(x[-2]==inf for x in rows))
    save('linear_program','seed groups settings eta cut atoms functional analytic independent error',rows)
if __name__=='__main__':main()
