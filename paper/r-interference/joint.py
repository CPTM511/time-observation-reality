"""Complementary path axes on raw 20-ion data, retrospective.
The tail bound pays for all observable types, all pairs, times and signed
Pauli assignments, not merely the angles and multipliers we tried."""
from pair_screen import get,getm,save
from math import sqrt,comb,log,exp
from itertools import permutations,product
import numpy as np
PAIRS=[(i,j)for i,j in permutations(range(20),2)if (i-j)%3]
assert len(PAIRS)==266
M=8*len(PAIRS)*9*2*4
def types(n):
    return (2*n+1)*comb(n+3,3)
def family(n):return log(types(n)*M)
def grid():
    a=np.array([1,1.25,sqrt(2),1.6,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10,12])
    a=np.r_[1/a[:0:-1],a]
    v=np.array([0,.125,.25,.375,.5,.625])
    w=np.array([.025,.05,.075,.10,.125,.15,.175,.2,.225,.25,.275,.30,.35,.4,.45,.5])
    A,B,Q,L=np.meshgrid(a,a,v,w,indexing='ij')
    T=np.stack([u.ravel()for u in [A,B,Q,L]],axis=1)
    S=np.array([A,B,1./A,1./B])
    zz=1.+L*(2*Q-S)
    yes=np.min(zz,axis=0)>1e-8
    P=1.+L*(1/sqrt(2)-Q);J=1.+L*(-1/sqrt(2)-Q)
    assert np.min(J)>0.
    return T[yes.ravel()],np.log(np.concatenate([[P,J],zz],axis=0)[:,yes])
def metrics(C,nz):
    r=sum(np.linalg.norm(C@np.array([1,s]))for s in [1,-1])/2
    h=2*np.sqrt(nz[:2]*nz[2:]).sum()/nz.sum()
    z=np.array([np.trace(abs(C)),abs(C[0,1])+abs(C[1,0])])/sqrt(2)
    return r,h,z
def getdata(t,X,W,i,j):
    A,B=X[:,:,i],X[:,:,j]
    mask=(W[:,i]=='Z')&(W[:,j]=='Z')
    a,b=A[mask],B[mask]
    assert len(a)==3
    zz=np.bincount(((1-a)+(1-b)/2).astype(int).ravel(),minlength=4)
    return zz
def setup(t,n,i,j,C,H):
    R,L,z=metrics(C,H)
    k=z.argmax()
    a,b=C[0,k],C[1,1-k]
    good=round(n*(1+z[k]/sqrt(2)))
    signs=[1 if w>=0 else -1 for w in [a,b]]
    counts=np.array([good,2*n-good,*H])
    assert counts.sum()==3*n
    return [t,i,j,n,*C.ravel(),*H,R,L,R-L,z[k],z[k]-L,k,*signs,good],counts
def scan(Y):
    P,G=grid()
    x=[];y=[]
    for index,(row,cts)in enumerate(Y):
        n=row[3]
        logs=cts@G
        k=logs.argmax();v=logs[k];b=family(n)
        p=min(0.,b-v)
        diff=(logs-b-log(100))/(P[:,3]*n)
        a=diff.argmax()
        x.append([*row,v,p,exp(p),*P[k],diff[a],*P[a]])
        if p<-log(100):y.append(x[-1])
    y.sort(key=lambda z:z[22])
    return x,y
def run():
    allrows=[];passed=[]
    for t,X,W in get():
        V,C=getm(X,W)
        n=3*X.shape[1]
        for i,j in PAIRS:
            nz=getdata(t,X,W,i,j)
            row,counts=setup(t,n,i,j,C[i,j],nz)
            allrows.append(row)
            # no evidence from a witness of this form if the score is nonpositive
            if row[16]>0:passed.append((row,counts))
    titles='t i j n xx xy yx yy pp pm mp mm budget capacity gap simple s_gap crossed sign1 sign2 hits'
    save('two_axes',titles,allrows)
    evidence,retained=scan(passed)
    more=' log_e log_p p_max theta1 theta2 center bet allowance rtheta1 rtheta2 rcenter rbet'
    save('candidate_tests',titles+more,evidence);save('retained',titles+more,retained)
    print(M,'all positive',sum(r[14]>0 for r in allrows),len(evidence),'retained',len(retained))
    for row in retained:
        print(*row[:3],*(round(float(row[k]),6)for k in (14,16,21,22,28)),row[17],row[18:20])
if __name__=='__main__':run()
