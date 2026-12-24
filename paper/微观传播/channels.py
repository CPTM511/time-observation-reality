"""Dyadic temperature changes to distinguish two independent optical modes.
Each input is the SUM of two interval entropies and spatial derivatives.
Fourier and wave results are excluded from the inverse function.
"""
from thermal import observations
from microscopic import cutpoints,write
from scattering import clocks
import numpy as np
from math import exp,expm1,sqrt,acosh
from itertools import combinations

def require(t,why):
    if not t:raise ValueError(why)
def unmix(table,gamma=1/3):
    # rows T, 2T, 4T. columns total entropy and two partials.
    (A,x,y),(B,v,w)=np.diff(table,axis=0)/gamma
    require(0<A<B,'order')
    P=exp(-2*A)
    u=.5*(P-4*expm1(B-2*A-np.log(4.)))
    disc=u*u-4*P
    require(disc>0,'discriminant')
    u1=(u+sqrt(disc))/2
    u2=P/u1
    require(0<u2<u1<1,'invalid_root')
    z=np.array([acosh(1/sqrt(q))for q in (u1,u2)])
    M=np.array([np.tanh(z),2*np.tanh(2*z)])
    sig=np.linalg.svd(M,compute_uv=False)[-1]
    deriv=np.linalg.solve(M,np.array([[x,y],[v,w]]))
    require(max(deriv[:,0])<0<min(deriv[:,1]),'sign')
    return z,2*z[:,None]/abs(deriv),sig,u1-u2

def run():
    cases=[];table=[];inputs=[]
    for m in [8,16,32,48,64]:
        points=cutpoints(m)
        cache={}
        for d1,d2 in [(0.,.55),(.22,.47),(.35,.35)]:
            references=np.array([clocks(m,p,points)[1]for p in (d1,d2)])
            for r in (.15,.3,.6):
                block=[]
                for k in [r,2*r,4*r]:
                    arr=[]
                    for p in (d1,d2):
                        if (p,k) not in cache:cache[p,k]=observations(m,p,k,points,True)
                        arr.append(cache[p,k])
                    block.append(tuple(a+b for a,b in zip(*arr)))
                for j,order in [(1,2),(2,4)]:
                    base=dict(m=m,delta1=d1,delta2=d2,temperature=r,order=order)
                    valid=[]
                    for a,b in combinations(range(6),2):
                        data=np.array([[F[0][a,b],F[j][a,b],F[j][b,a]] for F in block])
                        inputs.append({**base,'a':a,'b':b,
                            **{str(2**i)+'_'+n:F[t] for i,F in enumerate(data)for t,n in enumerate(('S','left','right'))}})
                        truth=references[:,[a,b],[b,a]]
                        result={**base,'a':a,'b':b,'ref1':truth[0,0],'ref2':truth[1,0],
                            'back1':truth[0,1],'back2':truth[1,1]}
                        try:
                            z,D,sig,gap=unmix(data)
                            err=np.max(abs(D/truth-1))
                            result.update(status='ok',z1=z[0],z2=z[1],smin=sig,root_gap=gap,
                                estimate1=D[0,0],estimate2=D[1,0],reverse1=D[0,1],reverse2=D[1,1],max_frac=err)
                            valid.append(err)
                        except (ValueError,np.linalg.LinAlgError)as e:result.update(status=str(e))
                        table.append(result)
                    cases.append({**base,'returned':len(valid),'under1percent':sum(t<.01 for t in valid),
                        'within5percent':sum(t<.05 for t in valid),'max_all':max(valid)if len(valid)==15 else np.inf,
                        'worst_returned':max(valid)if valid else np.inf})
                    if m==64 and j==2:print(cases[-1],flush=True)
    write('thermal_sum',inputs);write('separated',table);write('separation_summary',cases)
if __name__=='__main__':run()
