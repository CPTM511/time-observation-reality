"""Paired phase clocks. Dense measurement, block dual and interval-free binomial checks.
All generated inputs are artificial, never human or instrument observations.
"""
import numpy as np, csv, math
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parent/'results'
root.mkdir(exist_ok=True)
def save(name,keys,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(keys.split());w.writerows(rows)
def ref(D):
    r=np.sin(np.arange(1,D+1)*np.pi/(D+1))
    return r/np.linalg.norm(r)
def harm(r,h):
    return r[:-h]@r[h:]
def rate(m,p,c,A,B,rev):
    return (1+4*c*A*(np.hypot(p,1-p) if rev else np.sqrt(.5))+2*c*c*B)/m
def test(m,p,eta,r,rev):
    D=len(r);c=eta*np.sqrt(p*(1-p))
    A,B=harm(r,1),harm(r,2)
    a=np.array([[p,c],[c,1-p]])
    b=a[::-1,::-1] if rev else a
    # reversed second spin has been changed to the common rotating basis
    base=np.kron(np.outer(r,r),np.kron(a,b))
    j=np.tile([0,1,1,2],D)
    total=np.repeat(np.arange(D),4)+j
    state=base*(total[:,None]==total[None,:])
    def gram(w):
        F=np.array([w,[1,0],[0,1],w])
        return F@F.T
    same=gram([np.sqrt(.5)]*2)
    ptrans=same.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    X=np.kron(np.eye(2),np.array([[0,1],[1,0]]))
    sep=X@ptrans@X if rev else same
    read=gram(np.array([p,1-p])/np.hypot(p,1-p)) if rev else same
    metrics=[]
    for E in (read,sep):
        seed=np.tile(E,(D,D))*(total[:,None]==total[None,:])/m
        assert np.linalg.eigvalsh(seed).min()>-1e-12
        norm=0;pr=[]
        for k in range(m):
            rot=np.exp(2j*np.pi*k*(j[:,None]-j[None,:])/m)
            norm=norm+seed*rot
            pr.append(np.vdot(seed*rot,state*rot).real)
        assert np.max(abs(norm-np.eye(len(j))))<1e-12 and np.ptp(pr)<1e-12
        metrics.append(pr[0])
    # dual for uniform discrete time. Each missing edge is covered by its two singular-vector projections
    dual=np.zeros_like(state)
    for t in np.unique(total):
        blocks=[np.where((total==t)&(j==h))[0] for h in range(3)]
        for l,I in enumerate(blocks):
            dual[np.ix_(I,I)]+=state[np.ix_(I,I)]
            for J in blocks[l+1:]:
                if len(I)*len(J)==0:continue
                u,s,v=np.linalg.svd(state[np.ix_(I,J)],full_matrices=False)
                dual[np.ix_(I,I)]+=(u*s)@u.T
                dual[np.ix_(J,J)]+=(v.T*s)@v
    dual/=m
    least=np.linalg.eigvalsh(dual-state/m).min()
    G=rate(m,p,c,A,B,rev);S=rate(m,p,c,A,B,False)
    err=max(abs(metrics[0]-G),abs(metrics[1]-S),abs(np.trace(dual)-G),-least)
    assert err<2e-12
    return [m,p,eta,D,rev,A,B,G,S,G-S,*metrics,dual.trace(),least,err]
def binary():
    rows=[]
    for p,eta,f,t,h in product((.5,.73,.9),(.35,.9,1.),(.2,.5),(.23,1.17,2.03),(1.4,2.8,4.23)):
        def state(t,rev):
            c=eta*np.sqrt(p*(1-p))
            a=np.array([[p,c*np.exp(-1j*t)],[c*np.exp(1j*t),1-p]])
            return np.kron(a,a.conj() if rev else a)
        def succ(rev):
            d=f*state(t,rev)-(1-f)*state(h,rev)
            return .5*(1+abs(np.linalg.eigvalsh(d)).sum())
        x,y=succ(0),succ(1)
        assert abs(x-y)<1e-12
        rows.append([p,eta,f,t,h,x,y,abs(x-y)])
    save('binary','p eta prior phase_1 phase_2 parallel mirrored diff',rows)
def exact_tail(n,k,u):
    z=math.comb(n,k)*u**k*(1000-u)**(n-k);acc=z
    for j in range(k,n):
        z,remain=divmod(z*(n-j)*u,(j+1)*(1000-u));assert remain==0
        acc+=z
    return acc
def power():
    rows=[]
    for n,k,a,b,D in [(1213,748,593,634,5),(763,516,647,697,0)]:
        A,B=(harm(ref(D),1),harm(ref(D),2)) if D else (1,1)
        s,g=[rate(3,.9,.27,A,B,rev) for rev in (0,1)]
        assert s+.01<a/1000<b/1000<g-.01
        low,high=[exact_tail(n,k,u) for u in (a,b)]
        den=1000**n
        assert 20*low<den and 10*high>9*den
        rows.append([D or 'ideal',s,g,n,k,a,b,low/den,high/den])
    save('decision','levels p_sep p_joint n threshold p0_per_mille p1_per_mille alpha power',rows)
if __name__=='__main__':
    rows=[test(m,p,e,ref(d),r) for m,p,e,d,r in product((3,4,7),(.5,.65,.9,1.),(0,.6,.9,1.),(1,2,3,5,9),(0,1))]
    rng=np.random.default_rng(18421)
    for _ in range(120):
        r=rng.random(rng.integers(1,10))
        rows.append(test(rng.integers(3,9),rng.random(),rng.random(),r/np.linalg.norm(r),rng.integers(2)))
    save('rates','ticks p eta D mirrored A B predicted sep gap matrix_global matrix_sep dual least_slack residual',rows)
    binary();power()
    out=[]
    for d in range(1,101):
        r=ref(d);a,b=harm(r,1),harm(r,2)
        assert abs(a-np.cos(np.pi/(d+1)))<1e-12
        out.append([d,a,b,*[rate(3,.9,.27,a,b,s) for s in (0,1)]])
    save('levels','D A B sep global_mirrored',out)
    print(len(rows),max(x[-1] for x in rows),out[4])
