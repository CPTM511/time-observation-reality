"""Stress tests of the classification using a direct LP over every node and date.
All inputs in this file are mathematical constructions, not measured clock readings.
"""
import networkx as nx
import numpy as np
import itertools,collections
from scipy.optimize import linprog
from compare_io import check,store

def edges(G):
    return sorted(tuple(sorted(e))for e in G.edges())
def signed(G,loops):
    E=edges(G);cols={k:j for j,k in enumerate(E)}
    R=np.zeros((len(loops),len(E)),dtype=int)
    for i,r in enumerate(loops):
        for a,b in zip(r,r[1:]+r[:1]):
            R[i,cols[min(a,b),max(a,b)]]=1 if a<b else -1
    return R
def direct(G,W,y,delta=0):
    """Brute force node-time problem. The reference point fixes global translation."""
    m,T=W.shape;n=len(G)
    obs=np.zeros((m,n*T+1))
    for j,(a,b)in enumerate(edges(G)):
        obs[j,a*T:a*T+T]=W[j]
        obs[j,b*T:b*T+T]=-W[j]
    Z=np.kron(np.eye(n),np.diff(np.eye(T),axis=0))
    K=np.vstack([Z,-Z])
    A=np.vstack([np.column_stack([K,-np.ones(len(K))]),obs,-obs])
    h=np.r_[np.zeros(len(K)),y+delta,-y+delta]
    opt=linprog(np.eye(n*T+1)[-1],A_ub=A,b_ub=h,bounds=[(0,0)]+[(None,None)]*(n*T-1)+[(0,None)])
    if opt.status==2:return np.inf
    check(opt.success,opt.message)
    check(max(A@opt.x-h)<1e-6,'direct witness')
    return opt.fun

def isolated(G,R,W,y,delta=0):
    B=nx.incidence_matrix(G,nodelist=range(len(G)),edgelist=edges(G),oriented=True).toarray().T
    cus=np.cumsum(W,1)[:,:-1]
    dt=np.einsum('je,ev,et->jvt',R,B,cus)
    cost=abs(dt).sum((1,2));gap=np.maximum(0,abs(R@y)-delta*abs(R).sum(1))
    if np.any((cost<1e-12)&(gap>=1.e-9)):return np.inf
    return np.max(np.divide(gap,cost,out=np.zeros(len(R)),where=cost>=1e-12),initial=0)
def uniform(G,availability):
    W=np.array([availability[a]&availability[b]for a,b in edges(G)],float)
    check(np.any(np.all(availability,axis=0)),'global overlap')
    return W/W.sum(1)[:,None]
def theta(G,paths,m):
    """Two disjoint nontrivial paths left/right, all other clocks continuous."""
    P,Q,U=sorted(paths,key=lambda p:-len(p))[:3]
    check(len(Q)>=3 and set(P[1:-1]).isdisjoint(Q[1:-1]),'theta')
    t=np.arange(-m,m+1);L=len(t)
    availability=np.ones((len(G),L),bool)
    availability[P[1:-1],:]=t<=0;availability[Q[1:-1],:]=t>=0
    W=uniform(G,availability)
    y=np.zeros(len(W))
    # Only full-time edges incident to terminal B carry a signal.
    b=P[-1]
    for i,(j,k)in enumerate(edges(G)):
        if np.min(W[i])>0:y[i]=m*((k==b)-(j==b))
    return W,y,L

def blocks(G,loops):
    H=nx.Graph()
    for i,c in enumerate(loops):
        H.add_edges_from((len(G)+i,j)for j in c)
    check(nx.is_forest(H),'cactus incidence graph')
    L=max((nx.shortest_path(H,i,j)for h in nx.connected_components(H)
           for i,j in itertools.combinations(sorted(h),2)),key=len)
    order=(len(L)-1)//2
    check(L[0]<len(G)and L[-1]<len(G),'leaf endpoints')
    on=np.ones((len(G),2),bool);E=edges(G);y=np.zeros(len(E))
    for k in range(order):
        s,c,d=L[2*k:2*k+3]
        v=loops[c-len(G)]
        A,B=sorted(nx.all_simple_paths(nx.Graph(nx.utils.pairwise(v,cyclic=True)),s,d),key=len)
        on[B[1:-1],1]=False
        y[E.index(tuple(sorted(A[:2])))]=1 if A[0]<A[1]else -1
    return uniform(G,on),y,order
def path_triple(G):
    for a,b in itertools.combinations(G,2):
        if min(G.degree(a),G.degree(b))<3:continue
        p=list(nx.node_disjoint_paths(G,a,b,cutoff=3))
        if len(p)>=3:return p
    return None
def test(G,m):
    E=edges(G);loops=sorted(nx.simple_cycles(G))
    C=signed(G,loops)
    if not len(loops):
        W=uniform(G,np.ones((len(G),2),bool))
        L=direct(G,W,np.arange(len(E),dtype=float))
        check(L==0,'tree')
        return dict(type='acyclic',n=len(G),k=len(E),n_loops=0,single=0,joint=L,predicted=0)
    cactus=bool(max(abs(C).sum(0))<=1)
    paths=path_triple(G)
    check(cactus==(paths is None),'classification')
    W,y,d=blocks(G,loops) if cactus else theta(G,paths,m)
    u=isolated(G,C,W,y);L=direct(G,W,y)
    check(abs(u-1)<1e-7 and abs(L-d)<1e-6,(E,u,L,d))
    return dict(type='cactus'if cactus else 'theta',n=len(G),k=len(E),n_loops=len(loops),single=u,
                joint=L,predicted=d)
def main():
    out=[];nxt=[];random=[]
    rng=np.random.default_rng(761407)
    for i,G in enumerate(nx.graph_atlas_g()):
        if len(G)<2 or not nx.is_connected(G):continue
        label=dict(graph_index=i)
        row=test(G,3)
        out.append(dict(**label,**row))
        if row['type']=='cactus':
            C=signed(G,sorted(nx.simple_cycles(G)))
            for k in range(6):
                W=rng.random((len(G.edges()),6))
                W/=W.sum(1)[:,None]
                y=rng.normal(size=len(W));delta=rng.uniform(0,.4)
                L=direct(G,W,y,delta);s=isolated(G,C,W,y,delta)
                check(L>=s-1.e-6 and L<=s*row['predicted']+1.e-6,'universal bound')
                random.append(dict(**label,draw=k,delta=delta,single=s,joint=L,upper=s*row['predicted']))
    print('atlas',len(out),collections.Counter(r['type'] for r in out),'random',len(random))
    G=nx.complete_graph(4)
    for i in (1,2,4,8,16,32,64):
        row=test(G,i);nxt.append(dict(case='complete',index=i,**row))
    for k in (2,3,4,5,10,25,50):
        G=nx.Graph()
        for j in range(k):nx.add_cycle(G,[j,j+1,k+j+1])
        row=test(G,1)
        nxt.append(dict(case='chain',index=k,**row))
    G=nx.Graph([(0,1),(0,2),(1,2),(0,3),(1,3)])
    W=np.array([[.5,.5],[1,0],[0,1],[1,0],[0,1]])
    y=np.array([1.,0,0,0,0])
    check(isolated(G,signed(G,list(nx.simple_cycles(G))),W,y)==1 and np.isinf(direct(G,W,y)),'impossible history')
    print('limits',len(nxt),'infeasible example ok')
    store('graph_atlas',out);store('graph_random',random);store('graph_limits',nxt)
if __name__=='__main__':main()
