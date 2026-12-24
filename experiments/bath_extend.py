"""Exploratory continuation using the closest training triple table with fixed nonnegative factors. No continuation fit on test files."""
from bath_analysis import *
from bath_rank import triple,check
from scipy.optimize import brentq
import itertools
def setup(x):
    F=x['flows'];g=x['groups'];w=F.sum(1)
    E=np.eye(4)[g];A=F@E;p=A/w[:,None]
    return F,g,w,E,A,p
def extend(x,h):
    F,g,w,E,A,p=setup(x)
    ret=[]
    for direction in [-1,1]:
        out=np.zeros_like(F)
        for i in range(4):
            for j in range(i,4):
                X=np.where(g==i)[0];Y=np.where(g==j)[0]
                X=X[np.argsort(p[X]@h)]
                Y=Y[np.argsort((p[Y]@h)*direction)]
                u=np.r_[0,np.cumsum(A[X,j])];v=np.r_[0,np.cumsum(A[Y,i])]
                d=np.maximum(0,np.minimum(u[1:,None],v[None,1:])-np.maximum(u[:-1,None],v[None,:-1]))
                out[np.ix_(X,Y)]=d
                out[np.ix_(Y,X)]=d.T
        assert np.max(abs(out.T-out))<1e-13 and np.max(abs(out@E-A))<1e-13 and np.max(abs(triple(out,g)-x['triples']))<1e-13
        ret.append(out)
    return ret
def obs(x,F):
    _,g,w,E,A,p=setup(x)
    return np.einsum('ah,ai,ab,bj,bk->hijk',p,E,F,E,p)
def four(v,l,edges):
    e=np.searchsorted(edges,v,side='right')
    q=64*e[:,:-3*l]+16*e[:,l:-2*l]+4*e[:,2*l:-l]+e[:,3*l:]
    return np.array([np.bincount(o,minlength=256)for o in q]).reshape(len(v),4,4,4,4)
def slope(a,b,c):
    x=b-a
    def der(z):
        return (c*x/(a+z*x)).sum()
    if der(0)<=0:return 0.
    if der(.999999999999)>=0:return .999999999999
    return brentq(der,0,.999999999999)
def logp(q):
    assert np.all(q>0)
    return np.log2(q/q.sum(-1,keepdims=True))
def score(x,counts,h):
    F,g,w,E,A,p=setup(x)
    low,high=extend(x,h)
    q=obs(x,F);u=obs(x,low);v=obs(x,high)
    train=counts[list(TRAIN)].sum(0)
    candidates=[(0.,q,F)]
    for s,law,H in [(-1.,u,low),(1.,v,high)]:
        t=slope(q,law,train)
        candidates.append((s*t,(1-t)*q+t*law,(1-t)*F+t*H))
    a,y,Z=max(candidates,key=lambda t:(logp(t[1])*train).sum())
    pair=E.T@F@E
    r=q.sum(0)
    assert np.max(abs(logp(r)-logp(q)))<1e-11
    c3=np.outer(h,h).reshape(4,1,1,4)
    def val(arr):
        norm=arr/arr.sum((-1,-2,-3,-4),keepdims=True)
        return (norm*c3).sum((-1,-2,-3,-4))
    comparators=[logp(pair),logp(r),logp(y),logp(train+.5),logp(train+train.transpose(3,2,1,0)+1)]
    res=np.array([-(counts*t).sum((1,2,3,4))/counts.sum((1,2,3,4))for t in comparators]).T
    return dict(theta=a,law3=y,flows=Z,scores=res,avg=res[list(TEST)].mean(0),train=res[list(TRAIN)].mean(0),counts=counts,measure=val(counts),range=[val(k)for k in [u,q,y,v]],eigen=[np.linalg.eigvalsh(B/np.sqrt(np.outer(w,w))) for B in[F,Z]],holdTV=[.5*abs(counts[list(TEST)].sum(0)/counts[list(TEST)].sum()-H).sum()for H in [q,y]],info2=-(r*logp(r)).sum(),info3=-(y*logp(y)).sum())
def bits(v,l):
    y=np.where(v>0,1.,-1.)
    def prod(idx):return np.stack([y[:,k*l:y.shape[1]-(max(idx)-k)*l]for k in idx]).prod(0).mean(1)
    a=np.array([prod([0,k])for k in range(1,5)]+[prod([0,1,1+k,2+k])for k in [1,2]]).T
    def relations(t):
        c,b,m,k,h,j=t
        e=b-c*c
        d=m-c*b
        disc=e*(k-b*b)-d*d
        w=h-c*c;r=j-c*c
        return dict(C=t,D=e,excess=disc/e,four=w,r4=w/e,fourexcess=(e*r-w*w)/e,difference=w-e)
    return dict(perfile=[relations(u)for u in a],training=relations(a[:4].mean(0)),test=relations(a[4:].mean(0)))
def main():
    v=center(data()[0])
    a=json.load(open('bath_analysis.json'))['primary'][0]
    y=four(v,100,a['cut'])
    h=np.array([-1.,-1.,1.,1.])
    out=score(check('train'),y,h)
    out['threshold0']=bits(v,100);out['threshold75']=bits(v-75,100)
    return out
if __name__=='__main__':put(main())
