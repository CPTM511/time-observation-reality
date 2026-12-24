"""Sharp binary triple lifts. Deterministic visible labels and ordinary reversal for the hidden states; reducibility permitted."""
import numpy as np, math, itertools
from bath_data import put
from bath_rank import triple
def J(z):
    if z>=1-1e-13:return math.inf
    return 2*z*math.atanh(z)
def spin(p,f,mode):
    assert 0<=p<=1 and f>=max(2*p-1,0)-1e-12 and f<=p+1e-12
    c=p*p-f
    if abs(c)<1e-13:return [[1,p,0]]
    if c<0:
        return [[1-p*p/f,0,0],[p*p/f,f/p,0]]
    if mode=='overlap':
        return [[.5,p,math.sqrt(c)],[.5,p,-math.sqrt(c)]]
    A=p-f-math.sqrt(max(0.,f*(1-2*p+f)))
    v=[[A,.5,.5],[A,.5,-.5]]
    if A<.5-1e-14:v.append([1-2*A,(p-A)/(1-2*A),0])
    return v
def vals(F):
    x=F.T
    v=abs(F-x).sum()/2;B=np.sqrt(F*x).sum()
    denom=F>1e-14
    S=(F[denom]*np.log(F[denom]/x[denom])).sum()if np.all(x[denom]>1e-14)else math.inf
    return np.array([v,B,S])
def formulas(pi,p,f):
    a=np.maximum(p*p-f,0.)**.5
    a[abs(p*p-f)<1e-13]=0
    t=np.maximum(p-f-np.sqrt(np.maximum(f*(1-2*p+f),0.)),0)
    x=pi*p;y=pi*(1-p)
    z=np.minimum(1,np.array([a[i]/(1-p[i])if y[i]>0 else 0 for i in [0,1]]+[max(a[i]/p[i]if x[i]>0 else 0 for i in [0,1])]))
    z[abs(z-1)<1e-13]=1
    m=np.r_[y,x.sum()]
    return np.array([pi@t+2*max(pi*t),m@np.sqrt(1-z*z),sum(g*J(q)for g,q in zip(m,z)if g>1e-15)])
def lift(p,f,mode):
    assert p[0]+p[1]>0
    p=np.asarray(p,float);f=np.asarray(f,float)
    P=p[::-1]/sum(p)
    assert P.min()>0
    a=[spin(*z,mode)for z in zip(p,f)]
    g=np.repeat([0,1],[len(v)for v in a])
    w,m,u=np.array(a[0]+a[1]).T
    w=w*P[g]
    F=np.zeros((len(g),len(g)))
    for i in [0,1]:
        idx=np.where(g==i)[0]
        for h in idx:
            k=h if u[h]==0 else idx[1] if h==idx[0]else idx[0]
            F[h,k]=w[h]*(1-m[h]-u[h])
    rows,cols=[np.where(g==k)[0]for k in [0,1]]
    i,j=rows,cols
    x=w[i]*m[i];y=w[j]*m[j];b=w[i]*u[i];c=-w[j]*u[j]
    if mode=='overlap':
        z=max(abs(u/m)[m>0])if m.min()>0 else max(np.abs(u[m>0]/m[m>0]))
        z=min(1,z)
    else:z=1.
    # With z=1 for TV, maximal directional mass is allocated first on each side.
    if z<1e-12:
        a0=np.outer(x,y)/x.sum();b0=a0
    else:
        def margins(h,k,total):
            a=np.maximum(k/z,0);b=np.maximum(-k/z,0);v=h-a-b
            if total-a.sum()>1e-14:
                v0=v*(total-a.sum())/v.sum()
                a+=v0;b+=v0;v-=2*v0
            return np.array([a,b,v])
        t=max(abs(b).sum(),abs(c).sum())/2/z
        d=margins(x,b,t);e=margins(y,c,t)
        assert np.min(d)>-1e-12 and np.min(e)>-1e-12
        def product(k):
            return np.outer(d[k],e[k])/d[k].sum()if d[k].sum()>1e-14 else np.zeros((len(x),len(y)))
        pos,neg,mid=[product(k)for k in range(3)]
        a0=mid+(1+z)*pos+(1-z)*neg
        b0=mid+(1-z)*pos+(1+z)*neg
    F[np.ix_(i,j)]=a0;F[np.ix_(j,i)]=b0.T
    assert F.min()>-1e-12
    F[abs(F)<1e-15]=0
    assert np.max(abs(F.sum(1)-w))<1e-12 and np.max(abs(F.sum(0)-w))<1e-12
    T=np.zeros((2,2,2))
    for h in [0,1]:
        M=np.array([[1-2*p[h]+f[h],p[h]-f[h]],[p[h]-f[h],f[h]]])
        T[h]=P[h]*(M if h==0 else M[::-1,::-1])
    diff=np.max(abs(T-triple(F,g)))
    assert diff<1e-11
    bound=formulas(P,p,f)
    chk=slice(0,1)if mode=='tv'else slice(1,3)
    actual=vals(F)
    assert np.allclose(bound[chk],actual[chk],rtol=1e-9,atol=1e-11), (mode,p,f,F,bound,actual)
    return dict(variation=float(actual[0]),B=float(actual[1]),S=(float(actual[2])if np.isfinite(actual[2])else 'inf'),flows=F,lump=g,tensor=T,bound=[v if np.isfinite(v)else 'inf'for v in bound],residual=diff)
def ring(t):
    A=np.roll(np.eye(4),1,axis=1)
    return ((1+t)*A+(1-t)*A.T)/8
def tags(F,V):
    M=(F+F.T)/2;H=(F-F.T)/2
    A=np.roll(np.eye(3),1,axis=1)
    return ((1+V)*np.kron(M+H/V,A)+(1-V)*np.kron(M-H/V,A.T))/6
def frontier(k,v,eps=0):
    G=np.array([0,0,1,1])
    if v>=math.sqrt(k):
        F=tags(ring(math.sqrt(k)),v)
        g=np.repeat(G,3)
    else:
        w=v*v/k;z=k/v
        assert z<=1-eps+1e-14
        F=np.zeros((8,8))
        F[:4,:4]=w*ring(min(1,z/(1-eps)))
        F[4:,4:]=(1-w)*ring(0)
        F=(1-eps)*F+eps*np.outer(F.sum(1),F.sum(1))
        g=np.tile(G,2)
    assert F.min()>-1e-12 and abs(F.sum()-1)<1e-12 and abs(F.sum(0)-F.sum(1)).max()<1e-12
    assert np.max(abs(triple(F,g)-triple(ring(k**.5),G)))<1e-12
    actual=vals(F)
    if not eps:
        z=min(1.,max(v,k/v))
        assert np.allclose([v,1-v/z*(1-math.sqrt(1-z*z)),v/z*J(z)],actual,atol=1e-11)
    assert abs(actual[0]-v)<1e-12
    return [float(r) if np.isfinite(r)else 'inf'for r in actual]
def check_random(n):
    rng=np.random.default_rng(23122026)
    slack=np.full(3,np.inf)
    for p in range(n):
        N=rng.integers(3,16);k=rng.integers(1,N)
        Q=rng.exponential(size=(N,N));Q/=Q.sum(1)[:,None]
        w=np.linalg.solve(np.eye(N)-Q.T+np.ones((N,N)),np.ones(N))
        F=w[:,None]*Q;g=np.repeat([0,1],[k,N-k])
        t=triple(F,g);pi=t.sum((1,2))
        p=np.array([t[i,1-i].sum()for i in [0,1]])/pi
        f=np.array([t[i,1-i,1-i]for i in [0,1]])/pi
        err=(vals(F)-formulas(pi,p,f))*np.array([1,-1,1])
        assert min(err)>-1e-9
        slack=np.minimum(slack,err)
    return slack
def check_grid(n=10):
    qs=[]
    for i in range(1,n+1):
        p=i/n
        for f in [p*p]+[t/n for t in range(max(0,2*i-n),i+1)]:qs.append((p,f))
    h=0;err=0
    for i,j in itertools.product(qs,repeat=2):
        for mode in ['tv','overlap']:
            o=lift(*zip(i,j),mode)
            err=max(err,o['residual']);h+=1
    return dict(n=h,worst=err)
if __name__=='__main__':
    put(dict(random_5000=check_random(5000),checked=check_grid(),example={key:lift([.3,.45],[.05,.21],key)for key in ['tv','overlap']},lines={str(v):frontier(.36,v)for v in [.36,.37,.42,.48,.50,.58,.6,.7,.8,.9,1.]},ergodic={str(e):frontier(.36,.5,e)for e in [.15,.05,.01,.001,.0001,.00001]}))
