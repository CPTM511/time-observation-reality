"""Synthetic, time-independent interval inputs and deliberately bad controls.
RNG 26061223. Stored relative errors apply to the tested profiles only.
"""
import numpy as np
from pathlib import Path
import csv
from itertools import combinations
from jet_clocks import four,five,matrix,split
directory=Path(__file__).parent/'results'
def write(name,cols,rows):
    with (directory/(name+'.tsv')).open('w',encoding='utf-8',newline='')as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        for row in rows:
            w.writerow([f'{x:.11g}'if isinstance(x,(float,np.floating)) else x for x in row])

def synthetic(l,r,s,c,p,mode='clean'):
    """N=d ell/d x, with optical position x an independently known primitive.
    Uses the vacuum pullback directly (not the inverse code's hyperbolic chords).
    """
    w=0.76
    X=l+p*np.sin(w*l)/w
    xp=1+p*np.cos(w*l)
    xpp=-p*w*np.sin(w*l)
    N=1/xp
    S=np.zeros((len(l),len(l)));D=S.copy()
    for z in [r,s]:
        u=X.copy()
        up=xp.copy()
        upp=xpp.copy()
        if mode=='moving' and z==r:
            u=X+.19*np.sin(1.4*X+.15)
            up=xp*(1+.266*np.cos(1.4*X+.15))
            upp=xpp*(1+.266*np.cos(1.4*X+.15))-.3724*xp*xp*np.sin(1.4*X+.15)
        if z>0:
            u=np.exp(2*z*u)
            upp=2*z*u*(upp+2*z*up**2)
            up=2*z*u*up
        for i,j in combinations(range(len(l)),2):
            S[i,j]+=c/6*np.log((u[j]-u[i])/np.sqrt(up[i]*up[j]))
            D[i,j]+=c/6*(-up[i]/(u[j]-u[i])-.5*upp[i]/up[i])
            D[j,i]+=c/6*(up[j]/(u[j]-u[i])-.5*upp[j]/up[j])
    S+=S.T
    if mode!='bare':
        g=.09*np.sin(1.17*l-.64)+1.9
        S+=g[:,None]+g[None,:]
        D+=.1053*np.cos(1.17*l-.64)[:,None]
    np.fill_diagonal(S,0)
    np.fill_diagonal(D,0)
    return S,D,N,X
def metrics4(S,D,N,X,c,r,s):
    nu,d,k,chk=four(S[:4,:4],D[:4,:4],c)
    z=nu[:,None]/nu[None,:]
    exact=N[:4,None]/N[None,:4]
    true=2*N[:4,None]*np.abs(X[:4,None]-X[None,:4])
    mask=~np.eye(4,dtype=bool)
    err=max(abs((2*d*nu[:,None])[mask]/true[mask]-1))
    return np.max(abs(z/exact-1)),err,abs(k-s/r),np.max(abs(nu*r/N[:4]-1)),chk

def metrics5(D,N,all_sets=False):
    v,gap,res=five(D,all_sets)
    true=N[:,None]/N[None,:]
    return np.max(abs((v[:,None]/v[None,:])/true-1)),gap,res

def test_table():
    rng=np.random.default_rng(26061223)
    rows=[]
    good=[]
    for i in range(240):
        L=np.r_[0,np.cumsum(rng.uniform(.37,1.2,size=5))]-1.6
        c=rng.choice([.5,1,2,3])
        p=rng.uniform(-.52,.52)
        r=rng.uniform(.42,1.35)
        k=[0,.25,.6,.82,.94,.99][i%6]
        s=r*k
        S,D,N,X=synthetic(L,r,s,c,p)
        v=metrics5(D[:5,:5],N[:5])
        all6=metrics5(D,N,True)
        try:
            q=metrics4(S,D,N,X,c,r,s)
            status='ok'
            good.append(q)
        except (ValueError,OverflowError)as exc:
            q=('',)*5
            status=str(exc)
        rows.append((i,c,p,r,k,*L,*v,*all6,status,*q))
    write('stationary','id c modulation hot cold_ratio l0 l1 l2 l3 l4 l5 err5 gap5 residual5 err6 gap6 residual6 status4 err4 radar4 k_abs4 local_scale4 residual4',rows)
    print('stationary n4',len(good),'worst e5',max(q[11]for q in rows),'4 worst',np.max(good,axis=0))
    if max(q[11] for q in rows)>3e-5:raise ArithmeticError('five sites')
def observations(S,D,h,pert,rng):
    m=len(S)
    SW=S.copy()
    DW=D.copy()
    for i,j in combinations(range(m),2):
        v=rng.normal(0,pert)
        SW[i,j]+=v;SW[j,i]+=v
        DW[i,j]+=rng.normal(0,pert/h)
        DW[j,i]+=rng.normal(0,pert/h)
    return SW,DW
def trial():
    L=np.array([-1.7,-.61,.33,1.41,2.76,3.91])
    p=.32
    c=1.
    r=1.2
    rng=np.random.default_rng(328330)
    rows=[];summary=[];ctrl=[]
    for k in (0,.4,.8,.95,.99,1.):
        s=k*r
        S,D,N,X=synthetic(L,r,s,c,p)
        for mode in ('bare','clean','moving'):
            SW,DW,_,_=synthetic(L,r,s,c,p,mode)
            M=matrix(DW,True)
            sing=np.linalg.svd(M/np.linalg.norm(M,axis=1)[:,None],compute_uv=False)
            rec=[]
            for name in ('4','5','6'):
                try:
                    if name=='4':
                        if k==1:raise ValueError('equal')
                        a=metrics4(SW,DW,N,X,c,r,s)
                        rec.extend(['ok',a[0],a[1],a[-1]])
                    else:
                        n=int(name)
                        a=metrics5(DW[:n,:n],N[:n],n>5)
                        rec.extend(['ok',*a])
                except (ValueError,OverflowError)as exc:rec.extend([str(exc),'','',''])
            ctrl.append([mode,k,*sing[-3:],*rec])
        if k==1:continue
        for noise in [1e-10,1e-8,1e-6,1e-4]:
            errs=[[],[],[]]
            for it in range(200):
                SW,DW=observations(S,D,1,noise,rng)
                rec=[]
                for i in range(3):
                    try:
                        if i==0:
                            q=metrics4(SW,DW,N,X,c,r,s)
                            e=max(q[:2])
                            rec.extend(['ok',e,q[0],q[1],q[-1]])
                        else:
                            n=4+i
                            q=metrics5(DW[:n,:n],N[:n],i==2)
                            e=q[0]
                            rec.extend(['ok',e,*q])
                        errs[i].append(e)
                    except (ValueError,OverflowError)as exc:
                        rec.extend([str(exc),'','','',''])
                rows.append([k,noise,it,*rec])
            for n,vec in enumerate(errs,4):
                summary.append([k,noise,n,200,len(vec),sum(x<=.01 for x in vec),
                                *(np.quantile(vec,[.5,.95])if vec else ['',''])])
    write('controls','mode k s_3 s_2 s_1 status4 err4 radar4 internal4 status5 err5 gap5 res5 status6 err6 gap6 res6',ctrl)
    write('sensitivity','k sigma sites attempts returned within_1pct median_returned p95_returned',summary)
    write('noisy','k sigma rep status4 err4 z4 r4 res4 status5 err5 z5 gap5 res5 status6 err6 z6 gap6 res6',rows)
    print('noise',len(rows))
if __name__=='__main__':
    test_table()
    trial()
