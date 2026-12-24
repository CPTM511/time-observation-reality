"""Two nearby axes. Sharp tradeoff between phase interventions, path length
and independent preparations, including adaptive choices. No sampled data."""
from histories import *
from math import sin,cos,pi,log,log1p,ceil,expm1
def experiment(L):
    delta=pi/(2*L)
    def axis(i):
        a=(i%2)*delta
        return pure(np.array([cos(a),sin(a)]))
    return np.array([1.,0.]),[axis(i+1)for i in range(L)]
def log_survive(L,b):
    assert L>=1 and 0<=b<=L-1
    t=pi/(2*L)
    if b==L-1:return -np.inf
    def g(x):return log1p(-sin(x)**2)
    return (L-1-b)*g(t)+g((b+1)*t)
def exact_error(L,b,trials):
    return .5*np.exp(log_survive(L,b)*trials)
def samples(L,b,goal=.05):
    if b==L-1:return 1
    n=ceil(log(2*goal)/log_survive(L,b))
    assert exact_error(L,b,n)<=goal and exact_error(L,b,n-1)>goal
    return n
def verify():
    small=[];main=[];many=[]
    rng=np.random.default_rng(6320)
    for L in range(1,11):
        m=experiment(L)
        y=np.ones(L)
        for q in product(['0','.',pi],repeat=L-1):
            p=prob(m,(*q,'0'))
            y[q.count(pi):]=np.minimum(y[q.count(pi):],p)
        for b in range(L):
            t=np.exp(log_survive(L,b))
            f=prob(m,[pi]*b+['0']*(L-b))
            assert abs(t-y[b])<2e-12 and abs(f-t)<2e-12
            small.append([L,b,t,y[b],f,abs(t-y[b])])
    # Include arbitrary phase angles, skipping or measuring, and odd lengths.
    for L in [5,11,30,100,350]:
        m=experiment(L)
        for b in sorted(set([0,1,int(np.sqrt(L)),L//3,L-2,L-1])):
            a=np.exp(log_survive(L,b))
            vals=[]
            for _ in range(80):
                u=rng.integers(0,2,L-1)
                q=[str('0' if z else '.')for z in u]
                for j in rng.choice(L-1,b,replace=False):q[j]=rng.uniform(-pi,pi)
                vals.append(prob(m,[*q,'0']))
            f=prob(m,[pi]*b+['0']*(L-b))
            assert min(vals)>a-3e-11 and abs(f-a)<1e-11
            many.append([L,b,80,min(vals),a,f])
    for L in [2,4,8,16,32,64,100,256,1024,4096,10000,1000000]:
        for b in sorted(set([0,1,int(np.sqrt(L)),L//4,L//2,L-1])):
            if b>=L:continue
            main.append([L,b,-expm1(log_survive(L,b)),samples(L,b),samples(L,b,.01)])
    table('cost','slots phase_budget tv_success_gap copies95 copies99',main)
    table('exhaust','slots budget closed enumeration attained diff',small)
    table('continuous','slots budget tested smallest lower attained',many)
if __name__=='__main__':verify()
