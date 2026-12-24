"""Ancillary search for rational feasible points at minimum TV. Certificates are checked separately in bath_rank.py."""
from bath_data import *
from scipy.optimize import linprog
import itertools
ix=list(itertools.combinations(range(4),2))
def seq(q):
    return np.array([q[j,i,k]for j in range(4)for i,k in ix])
def C(z):
    a=np.zeros((4,4,4),dtype=z.dtype)
    for j in range(4):
        for t,(i,k)in enumerate(ix):a[j,i,k]=a[j,k,i]=z[6*j+t]
    return a
def A(a):
    b=a.sum(2)
    return np.array([b[i,k]-b[k,i]for i,k in ix]+[b.sum()//2])
def grid(name):
    a=json.load(open('bath_analysis.json'))['primary'][0]['directions']['quartiles'][name]['counts']
    u=np.array(a).reshape((4,4,4)).transpose(1,0,2)
    return u,u+u.transpose(0,2,1),abs(u-u.transpose(0,2,1))
def solve(name):
    _,q,d=grid(name)
    D=seq(d)
    h=np.stack([A(C(w)) for w in np.eye(24,dtype=int)]).T
    b=-A(q);b[-1]=0
    obj=np.zeros(25);obj[-1]=1
    g=np.eye(24);up=np.column_stack((np.vstack((g,-g)),-np.ones(48)))
    a=linprog(obj,A_eq=np.column_stack((h,np.zeros(7))),b_eq=b,A_ub=up,b_ub=np.zeros(48),bounds=list(zip(-D,D))+[(0,None)],integrality=np.ones(25))
    assert a.success
    p=np.rint(a.x[:-1]).astype(int)
    assert (abs(p)<=D).all()and np.array_equal(h@p,b)
    print(name,p)
    end=p
    pat=(1,-1,1,-1)
    if name=='test':
        e=-np.outer(pat,pat)*d[0]
        v=np.linalg.eigh(q[0]+e)[1][:,0]
        tgt=np.zeros(24);tgt[:6]=[v[i]*v[k]for i,k in ix]
        fit=linprog(tgt,A_eq=h,b_eq=b,bounds=list(zip(-D,D)))
        end=fit.x.round().astype(int)
        assert (abs(end)<=D).all() and np.array_equal(h@end,b)
        print('end',end)
    from scipy.optimize import brentq
    def at(t):
        return q+C((1-t)*p+t*end)
    x=brentq(lambda t:np.linalg.det(at(t)[0]),0,1)if name=='test'else 0.
    print('root',x)
    for j,v in enumerate(at(x)):
        def low(o):
            a=v[np.ix_(o,o)];r=3 if j==0 and name=='test' else 4
            b=np.linalg.cholesky(a[:r,:r])
            return min(b[np.tril_indices(r)].min(),np.linalg.solve(b,a[-1,:r]).min() if r==3 else 1e8)
        perm=max(itertools.permutations(range(4)),key=low)
        print(j,perm,low(perm))
if __name__=='__main__':
    for g in ['train','test']:solve(g)
