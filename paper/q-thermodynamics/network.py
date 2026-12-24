"""Coupled Gaussian independence, signed graph constraints and endpoint bounds.
Units k_B T=1. M is symmetric positive definite. L off-diagonal trap controls
are not used; the observed controls are diagonal."""
from protocol import *
from scipy.linalg import expm
from itertools import combinations,product
import networkx as nx
def witness(M,V,K,T):
    # V = endpoints, K nonnegative vector of upper bounds, all coordinates.
    n=len(K)
    H=np.diag(M);u=(np.diag(V[1])-np.diag(V[0]))/H
    B={};p={};q={}
    for i,j in combinations(range(n),2):
        if not M[i,j]:continue
        key=(i,j);m=M[i,j]
        vv=np.zeros((n,n))
        for h in range(n):
            if h!=i:vv[h,i]=M[j,h]-m*M[i,h]/H[i]
            if h!=j:vv[h,j]=M[i,h]-m*M[j,h]/H[j]
        vv*=2/m
        B[key]=vv
        p[key]=u[i]+u[j]-2*(V[1][i,j]-V[0][i,j])/m
        q[key]=T*(abs(vv)*K[:,None]).sum()
    return B,p,q
def random_checks():
    rng=np.random.default_rng(663178)
    rows=[]
    for n,steps in product([2,3,4,5,7], [1,4]):
        for trial in range(32):
            T=rng.uniform(.12,1.4)
            F=rng.normal(size=(n,n))
            M=F@F.T/n+np.eye(n)*.25
            V0=np.diag(rng.uniform(.3,1.6,n))
            K=rng.uniform(.2,1.8,(steps,n))
            V=V0.copy();A=np.zeros((n,n));cmax=0
            for k in K:
                def rhs(t,z):
                    u=z[:n*n].reshape(n,n)
                    v=k[:,None]*u
                    g=M@(np.eye(n)-v)
                    v-=np.diag(np.diag(v))
                    return np.r_[(g+g.T).ravel(),v.ravel()]
                init=np.r_[V.ravel(),A.ravel()]
                zz=solve_ivp(rhs,[0,T/steps],init,method='DOP853',
                              rtol=1.e-10,atol=1e-12,max_step=T/steps/16,dense_output=True)
                assert zz.success
                V,A=zz.y[:,-1].reshape(2,n,n)
                u=zz.sol(np.linspace(0,T/steps,101))[:n*n].reshape(n,n,-1)
                u[np.arange(n),np.arange(n)]=0
                cmax=max(cmax,np.max(abs(u)))
            B,p,q=witness(M,[V0,V],np.max(K,axis=0),T)
            E=max(abs((B[h]*A).sum()-p[h])for h in B)
            eps=max(abs(p[h])/q[h]for h in p)
            assert E<4e-9 and eps<=cmax+1.e-9
            rows.append([n,steps,trial,T,E,eps,cmax])
    save('network_checks','n steps trial duration residual bound sampled',rows)
    print('max residual',max(u[4]for u in rows))
def make():
    counts=[];odd=[];legal=[]
    graphs=nx.graph_atlas_g()
    for idx,g in enumerate(graphs):
        n=len(g)
        if n<1:continue
        B=np.zeros((g.number_of_edges(),n))
        for h,(i,j)in enumerate(g.edges()):B[h,[i,j]]=1
        d=n-(0 if len(B)==0 else np.linalg.matrix_rank(B))
        h=sum(1 for k in nx.connected_components(g)if nx.is_bipartite(g.subgraph(k)))
        assert d==h
        counts.append([idx,n,len(B),h])
        if not nx.is_connected(g)or n<2:continue
        M=np.eye(n)+.12*nx.to_numpy_array(g,nodelist=range(n))
        assert np.linalg.eigvalsh(M).min()>0
        if h:
            u=np.array([1-2*nx.bipartite.color(g)[i]for i in range(n)])
            T=1.
            def q(t):return .24*(3-2*t)*t*t
            def r(t):return 1.44*t*(1-t)
            def rhs(t,U):
                V=U.reshape(n,n)
                k=(1-u*r(t)/2)/(1+u*q(t))
                a=M@(np.eye(n)-k[:,None]*V)
                return (a+a.T).ravel()
            z=solve_ivp(rhs,[0,T],np.eye(n).ravel(),t_eval=np.arange(101)*.01,
                        method='DOP853',rtol=1e-10,atol=1e-13,max_step=.03)
            v=z.y.reshape(n,n,101)
            err=max(np.linalg.norm(v[:,:,j]-np.diag(1+u*q(t)))for j,t in enumerate(z.t))
            assert err<2e-10
            legal.append([idx,n,len(B),T,err])
        else:
            # Start with a bipartite colouring on a tree, close a conflicting edge.
            tree=nx.minimum_spanning_tree(g);cc=nx.bipartite.color(tree)
            u=np.array([1-2*cc[j]for j in range(n)])
            V0=np.eye(n);V1=np.diag(1+.24*u)
            D,p,q=witness(M,[V0,V1],np.full(n,2.),1.)
            v=max(abs(p[h])/q[h]for h in p)
            assert v>0
            odd.append([idx,n,len(B),v])
    print('graphs',len(counts),len(odd),len(legal))
    save('atlas','id n edges dimension',counts)
    save('bipartite','id n edges duration error',legal)
    save('odd','id n edges lower',odd)
def independent(t,e,n,K0=1.4,g=4.19):
    # M_aa=1; controlled volume assignment for bipartite graphs
    t=max(0.,min(t,1.))  # hold in equilibrium outside drive
    A=1+(K0-1)*(3-2*t)*t*t
    d=6*(K0-1)*t*(1-t)
    v=1-1/A;vd=g*d/A**2
    return 1+v*np.array(e[:n]),vd*np.array(e[:n])
def diagnostic():
    check=[]
    for e in [-.49,0.,.2,.49,.85]:
        M=np.array([[1,e],[e,1]])
        for s in [.05,.25,.5,.8,.95]:
            var,dot=independent(s,[-1,1],2)
            k=(1-.5*dot)/var;B=M@np.diag(dot/var/2)
            sig=np.diag(var);J=B@sig
            production=np.trace(B.T@np.linalg.inv(M)@B@sig)
            EP=(dot**2/var).sum()/4
            rate=J[0,1]-J[1,0]
            assert abs(production-EP)<1.e-11 and abs(rate-e*dot[1])<1.e-11
            for dt in (.02,.001,1e-5):
                # normalised clock s advances Gamma times as fast
                def fn(t,U):
                    v,d=independent(s+t*4.19,[-1,1],2);K=(1-.5*d)/v
                    return (-M@np.diag(K)@U.reshape(2,2)).ravel()
                u=solve_ivp(fn,[0,dt],sig.ravel(),rtol=1e-12,atol=1e-14,
                      method='DOP853').y[:,-1].reshape(2,2)
                measured=(u[0,1]-u[1,0])/dt
                check.append([e,s,dt,EP,rate,measured,abs(measured-rate)])
    save('short_lag','coupling s lag EP analytic finite difference',check)
    print('dt=1e-5 max residual',max(t[-1]for t in check if t[2]<.0001))
    triangle=[]
    for e in [.01,.05,.1,.2,.3,.49,.6,.75,.9]:
        M=np.full((3,3),e);np.fill_diagonal(M,1.)
        V=np.diag([1/1.4,2-1/1.4,1/1.4])
        B,p,q=witness(M,[np.eye(3),V],np.full(3,2.5),1/4.19)
        ep=abs(p[(0,2)])/q[(0,2)]
        assert abs(ep-e*(1-1/1.4)*4.19/(5*(1+e-2*e*e)))<1.e-12
        eig=np.linalg.eigvalsh(M)
        triangle.append([e,ep,eig[0],eig[-1]])
    save('triangle','e min_cross min_eig max_eig',triangle)
if __name__=='__main__':make();random_checks();diagnostic()
