"""Tight adversarial contamination for the scalar and two-axis witnesses.
Independent conic comparison optimises the eight hidden label assignments."""
from pair_screen import out,save
from itertools import product
import numpy as np
import clarabel as cb
from scipy.sparse import csc_matrix
from math import sqrt,comb,log
import csv
def retained(p,e):
    u=np.array(p).reshape(2,2)
    x=u.min(0);y=u.max(0)
    if e>=sum(y-x):return 1.-e
    k=1.-e-sum(x)
    if sum(y[x>0])<=k:z=y.copy()
    else:
        order=sorted(range(2),key=lambda i:y[i]/x[i] if x[i] else np.inf)
        i,j=order
        u=k/sum(x)
        if u*x[i]<=y[i]:z=x*u
        else:
            z=y.copy();z[j]=k-y[i]
    return 2*np.sqrt(z*x).sum()
def need(x,y,p,linear):
    def diff(e):
        r=(max(0.,abs(x)+abs(y)-2*e)/sqrt(2)if linear else
           np.hypot(max(abs(x)-e,0.),max(abs(y)-e,0.)))
        return r-retained(p,e)
    if diff(0.)<=1.e-13:return 0.
    if not linear and max(abs(x),abs(y))==1.:
        return max(min(abs(x),abs(y)),sum(abs(p[0:2]-p[2:4])))
    u=min((abs(x)+abs(y))/2 if linear else max(abs(x),abs(y)),1.)
    if diff(u)>=-1.e-13 and diff(1.-1e-7)>1.e-12:return 1.
    if diff(u)>0:u=1.
    # At all endpoints have to take the first zero, including flat pieces.
    l=0.
    for _ in range(65):
        m=(u+l)/2
        if diff(m)>1.e-13:l=m
        else:u=m
    return u
def solve(x,y,p,single=False):
    # vector per deterministic answer of B: probability, unnormalised Bloch x y z
    L=np.array(list(product([-1,1],repeat=3)))
    ids=[];d=0
    for i,(bx,by,bz)in enumerate(L):
        # A zero-probability outcome forces each positive hidden contribution
        # onto a ray. Remove the exposed face before numerical optimisation.
        c=int(bz<0);forced=[]
        if p[c]==0:forced.append([1.,0.,0.,-1.])
        if p[c+2]==0:forced.append([1.,0.,0.,1.])
        if not single and x==1:forced.append([1.,float(by),0.,0.])
        if not single and y==1:forced.append([1.,0.,float(bx),0.])
        if single and x+y==2:continue
        if len(forced)>=2:continue
        V=np.array(forced,dtype=float).T if forced else np.eye(4)
        ids.append((i,d,V));d+=V.shape[1]
    if d==0:return 1.
    var=np.zeros((len(L),4,d))
    for i,k,V in ids:var[i,:,k:k+V.shape[1]]=V
    W,X,Y,Z=var.transpose(1,0,2)
    wt=W.sum(0)
    axes=[L[:,1]@X,L[:,0]@Y]
    corr=[x,y]
    if single:axes=[sum(axes)/2];corr=[sum(corr)/2]
    A=[];b=[]
    for c,r in zip(corr,axes):
        for u in (1,-1):
            A.append((wt+u*r)/2);b.append((1+u*c)/2)
    for a,h in product((1,-1),repeat=2):
        A.append((W+a*Z)[L[:,2]==h].sum(0)/2)
    b.extend(p)
    cones=[cb.NonnegativeConeT(len(A))]
    for i,k,V in ids:
        if V.shape[1]==1:
            A.append(-W[i]);b.append(0.);cones.append(cb.NonnegativeConeT(1))
        else:
            A.extend(-var[i]);b.extend([0.]*4);cones.append(cb.SecondOrderConeT(4))
    s=cb.DefaultSettings();s.verbose=False
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=1e-10
    sol=cb.DefaultSolver(csc_matrix((d,d)),-wt,csc_matrix(A),np.array(b),cones,s).solve()
    assert str(sol.status) in ['Solved','AlmostSolved']
    return 1+sol.obj_val
def cert(n,good,nz):
    # Uniform over all allowed coefficients, cost depending only on the reported
    # outcome types. Use a grid to find a strong explicit certificate.
    M=153216
    k=log((2*n+1)*comb(n+3,3)*M*100)
    u=np.array([1.,1.125,1.25,sqrt(2),1.5,1.75,2.,2.5,3,3.5,4,4.5,5,5.5,6,7,8])
    u=np.r_[1/u[:0:-1],u]
    T,B,W=np.meshgrid(u,np.arange(0,6)*.125,.0125*np.arange(1,36),indexing="ij")
    a=1.+W*(2*B-T);b=1.+W*(2*B-1./T)
    s=np.minimum(T,1/T)
    q=good*np.log(1.+W*(1/sqrt(2)-B))+(2*n-good)*np.log(1.+W*(-1/sqrt(2)-B))
    def coeff(i):
        return np.where((a>1.e-8)&(b>1.e-8),
            nz[i]*np.log(np.maximum(1.e-9,a))+nz[i+2]*np.log(np.maximum(1.e-9,b)),-np.inf)
    score=(q[0]+coeff(0)[:,None]+coeff(1)[None,:]-k)/(W[0]*n)
    bound=score/(sqrt(2)-np.minimum(s[:,None],s[None,:]))
    i,j,l,m=np.unravel_index(bound.argmax(),bound.shape)
    return [bound[i,j,l,m],score.max(),u[i],u[j],B[0,l,m],W[0,l,m]]
def run():
    rows=[];cases=[];tests=[]
    with (out/'retained.csv').open() as f:
        for r in csv.DictReader(f):
            t,i,j,N,G=[int(r[a])for a in ('t','i','j','n','hits')]
            counts=np.array([int(r[a])for a in ('pp','pm','mp','mm')])
            p=counts/N;x,y=abs(float(r['xy'])),abs(float(r['yx']))
            cases.append((x,y,p))
            data=cert(N,G,counts)
            rows.append([t,i,j,need(x,y,p,True),need(x,y,p,False),*data])
            print(rows[-1][:3],*[round(w,7) for w in rows[-1][3:]])
    rng=np.random.default_rng(783321)
    for h in range(140):
        x,y=rng.uniform(size=2)
        p=rng.dirichlet(np.full(4,.8))
        if h%3==0:
            p=rng.multinomial(7,p)/7
        if h%10==0:x=1.
        cases.append((x,y,p))
    for i,(x,y,p)in enumerate(cases):
        for l in [True,False]:
            val=need(x,y,p,l);primal=solve(x,y,p,l)
            err=abs(val-primal)
            assert err<1.e-6,(i,l,val,primal,p,x,y)
            tests.append([i,int(l),x,y,*p,val,primal,err])
    print('conic residual',max(r[-1]for r in tests))
    save('j_contamination','t i j scalar pair certified margin theta1 theta2 offset step',rows)
    save('j_direct','index scalar x y pp pm mp mm analytic conic residual',tests)
if __name__=='__main__':run()
