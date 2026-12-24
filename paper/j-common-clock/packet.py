"""Finite entanglement Hamiltonian: phase estimates, group motion and bulk limit."""
from bridge import *
from scipy.integrate import quad
from time import perf_counter

def fprime(x):
    assert abs(x)<1.
    return quad(lambda q:1/np.sqrt(1-x*x*np.sin(q)**4),0.,pi/2,epsabs=2e-14,epsrel=2e-14)[0]

def fval(x):
    return 2*x*quad(lambda q:np.cos(q)**2/np.sqrt(1-x*x*np.sin(q)**4),
                    0.,pi/2,epsabs=2e-14,epsrel=2e-14)[0]

def envelope(n,u):
    y=np.arange(n)+.5-n*u
    sig=np.sqrt(n)/2
    g=np.exp(-.25*(y/sig)**2)
    g[abs(y)>4*sig]=0.
    return g/np.linalg.norm(g)

def test(n,rows,quadrows):
    T=perf_counter()
    pos=np.arange(n);C=correlation(pos)
    G=modular(n)
    nearest=-.5*(np.eye(n,k=1)+np.eye(n,k=-1))
    op=fast_read(G,C)
    e,W=np.linalg.eigh(G)
    samples=[];vals={}
    for u in [.25,.5]:
        b=4*u*(1-u)
        f=envelope(n,u)
        for x in [0.,.3,.6,.8,.9,.96,.99]:
            q=np.arccos(x)
            k=q-pi/2
            ψ=f*np.exp(1j*q*pos)
            E,amp1=contrast(pos,f,k,1,op)
            v,amp2=contrast(pos,f,k,2,op)
            e0=analytic(G,pos,ψ,1)
            v0=analytic(G,pos,ψ,2)
            vphysical=analytic(nearest,pos,ψ,2)
            vratio=v/vphysical
            exact=b*fprime(b*x)
            Ebulk=-fval(b*x)
            assert abs(v-v0)<1.e-8 and abs(E-e0)<1.e-10
            vals[u,x]=vratio
            rows.append([n,u,b,x,E,e0,Ebulk,v,v0,vphysical,vratio,exact,abs(vratio-exact),
                         amp1,amp2])
            samples.append((u,x,ψ,v))
    psi=np.column_stack([r[2]for r in samples])
    coords=W.T@psi
    for t in [.001,.4,1.,4.,8.]:
        dev=[]
        for sign in [1,-1]:
            end=W@(np.exp(-1j*sign*t*e)[:,None]*coords)
            dev.append(pos@(abs(end)**2))
        rates=(dev[0]-dev[1])/(2*t)
        for r,y in zip(samples,rates):
            u,x,_,v=r
            quadrows.append([n,u,x,t,y,v,abs(y-v)])
    print('N',n,'time',round(perf_counter()-T,2),'ratios',*[round(vals[u,.9],6) for u in [.25,.5]],
          'corner',np.tanh(.25*np.log(vals[.25,0.]*vals[.5,.9]/(vals[.25,.9]*vals[.5,0.]))),flush=True)

def run():
    rows=[];q=[]
    for n in (64,128,256,512,768):
        test(n,rows,q)
    report('packets','N u b x E_read E_direct E_bulk v_read v_direct v_physical ratio ratio_bulk ratio_diff noise_E noise_v',rows)
    report('motion','N u x tau centroid_velocity v_read abs_error',q)
    print('max center error at .001',max(r[-1]for r in q if r[3]==.001))

if __name__=='__main__':run()
