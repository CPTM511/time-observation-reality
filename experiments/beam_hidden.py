"""Synthetic five-dimensional transverse data. All log-units; continuity bounds versus unseen radii."""
from beam_focus import *
from itertools import product
p=5/8;q=3/8;delta=p/q;n=3
def triplet(d):
    x=np.log(np.arange(1.,4.))
    ell=np.array([0.,.2,.31])
    a=x+d/3
    r=p*(a-ell);f=sqrt(p*q)*(a+delta*ell)
    return r,f
def line(a,y):
    if a<=1:return np.inf,None
    z=root1(a,y)
    return (front(z,y)[1] if np.isfinite(z) else np.inf),z
def slopes(d):
    r,f=triplet(d)
    v=1-q*exp(delta*d[0]/3)
    out=[v];weights=[1.]
    for i in range(2):
        R=exp(r[i+1]-r[i])
        y=hypot(f[i+1]-f[i],sqrt(2*p/9)*(d[i+1]-d[i]))
        a=(1+v)/R
        b,z=line(a,y)
        if a<=1:return out+[None]*(2-i),weights,a
        v=1-b/R
        out.append(v);weights.append(weights[-1]*(R*exp(z))**2)
    return out,weights,a
def theory(t):
    tests=[]
    for signs in product([-1,1],repeat=3):
        d=np.array(signs)
        def f(b):
            out,wt,a=slopes(d*b)
            if t==0:return a-1
            if out[2] is None or not np.isfinite(out[2]):return -1
            return (out[2]+1/t if np.isfinite(t) else out[2])
        for b in np.arange(.001,.501,.001):
            if f(b)>0:
                u=brentq(f,0.,b,xtol=1.e-15)
                out,w,a=slopes(d*u)
                if t==0:w=w[:2]+[0]
                tests.append(dict(time=t,corner=signs,cost=u,weights=np.array(w)/sum(w),slopes=out))
                break
    return min(tests,key=lambda f:f['cost']) if tests else None
def value(d,w,t):
    x,g=triplet(d)
    b=sum(support(w[i],w[i+1],x[i+1]-x[i],hypot(g[i+1]-g[i],sqrt(2*p/9)*(d[i+1]-d[i])))for i in (0,1))
    return b-w[0]*(1-q*exp(delta*d[0]/3))-(w[2]/t if t>0 else 0)
def explore_corners():
    for t in [0, .001,.01,.10,.50,1.,2.,5.,20.,np.inf]:
        a=theory(t)
        if a:
            v=np.array(a['corner'])*a['cost']
            g=np.array([(value(v+e*1.e-6,a['weights'],t)-value(v-e*1.e-6,a['weights'],t))/(2.e-6)for e in np.eye(3)])
            print(t,a['corner'],a['cost'],a['weights'],g,g*np.sign(v))
        else:print(t,'none')

def menu():
    out=[]
    for l in [-81,*range(-80,81),81]:
        time=0 if l==-81 else float('inf') if l==81 else 10.**(l/20)
        def f(b):
            u,w,a=slopes(np.array([-b,b,-b]))
            if not time:return a-1
            return -1.e8 if u[2] is None or not np.isfinite(u[2]) else u[2]+1/time
        b=brentq(f,0.,.05,xtol=1.e-15)
        U,w,a=slopes(np.array([-b,b,-b]))
        if not time:w=w[:2]+[0.]
        w=np.array(w)/sum(w)
        out.append(dict(index=l,span=time if l!=81 else 'unbounded',weights=w.tolist(),d=b))
    return out
if __name__=='__main__':print(json.dumps(menu(),indent=2))
