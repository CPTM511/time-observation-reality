"""Exact fit of two monotone reports of one hidden value with box uncertainty.
Primal certificate: individuals admitted with an explicit two-coordinate chain.
Dual: disjoint chains of conflicting individuals. Exact decimal input."""
from trials import *
import networkx as nx
from fractions import Fraction as F
with src.open(encoding='utf-8-sig')as h:
    rows=list(csv.reader(h))[1:]
data={i:(F(v[1]),F(v[0])/F(v[2]))for i,v in enumerate(rows,1)if v[0]!='NaN'and v[1]!='NaN'}
def check(key,direction,pct,eta):
    D={i:(p*direction,w)for i,(p,w)in data.items()if key!='omit' or p<=10}
    if key=='cap':D={i:(direction*min(F(10),p*direction),w)for i,(p,w)in D.items()}
    u=F(pct)/100;h=F(str(eta))
    B={i:((p-h,p+h),(w*(1-u),w*(1+u)))for i,(p,w)in D.items()}
    c=nx.DiGraph();c.add_nodes_from(D)
    for i,(p,w)in B.items():
        for j,(q,z)in B.items():
            if p[1]<q[0]and w[0]>z[1]:c.add_edge(i,j)
    assert nx.is_directed_acyclic_graph(c)
    assert set(nx.transitive_closure_dag(c).edges)==set(c.edges)
    L=[-i for i in D]
    G=nx.Graph();G.add_nodes_from(L);G.add_nodes_from(D)
    G.add_edges_from((-i,j)for i,j in c.edges)
    M=nx.bipartite.maximum_matching(G,top_nodes=L)
    K=nx.bipartite.to_vertex_cover(G,M,top_nodes=L)
    retained=[i for i in D if i not in K and -i not in K]
    # Both feasibility and optimality are independently checked, even if
    # multiple maximum matchings / optimal subsets exist.
    H=nx.DiGraph();H.add_nodes_from(retained)
    for i in retained:
        for j in retained:
            if any(B[i][k][1]<B[j][k][0] for k in range(2)):H.add_edge(i,j)
    assert nx.is_directed_acyclic_graph(H)
    chain=[];marks=[F(-1000),F(-1000)]
    for ix,i in enumerate(nx.lexicographical_topological_sort(H)):
        marks=[max(B[i][k][0],marks[k])for k in range(2)]
        assert all(B[i][k][0]<=marks[k]<=B[i][k][1]for k in range(2))
        chain.append([ix,i,*map(str,marks)])
    cover=nx.DiGraph();cover.add_nodes_from(D)
    cover.add_edges_from((-i,j)for i,j in M.items()if i<0)
    paths=[]
    for i in D:
        if cover.in_degree(i):continue
        path=[i]
        while cover.out_degree(path[-1]):path.append(next(iter(cover.successors(path[-1]))))
        assert all(c.has_edge(v,w)for a,v in enumerate(path)for w in path[a+1:])
        paths.append(path)
    assert sorted(i for p in paths for i in p)==sorted(D)
    assert len(paths)==len(retained)==len(D)-len(M)//2
    err=max([float((a-b)/(a+b))for i,(p,a)in D.items()for j,(q,b)in D.items()
             if p+h<q-h and a>b]+[0])
    return ([key,direction,pct,eta,len(D),len(c.edges),len(retained),len(D)-len(retained),err],
          chain,[[k,' '.join(map(str,p))]for k,p in enumerate(paths)])
def run():
    stats1=[];xx=[];zz=[]
    for mode in ['all','cap','omit']:
        for sign in [-1,1]:
            for u in [0,5,10,20]:
                for eta in [0,.5,1]:
                    v,x,y=check(mode,sign,u,eta)
                    stats1.append(v)
                    xx.extend([*v[:4],*a]for a in x)
                    zz.extend([*v[:4],*a]for a in y)
    save('monotone','version sign percent rating_error n conflicts max_kept min_outside full_error',stats1)
    save('primal','version sign percent rating_error position row oriented_speed ratio',xx)
    save('dual','version sign percent rating_error set rows',zz)
    # descriptive, no individual attribution
    vals=[]
    for mode in ['all','cap','omit']:
        rows=np.array([(i,float(p),float(w))for i,(p,w)in data.items()if mode!='omit' or p<=10])
        if mode=='cap':rows[:,1]=np.minimum(10,rows[:,1])
        for lab,s in [('duration_ratio',rows[:,2]),('raw_seconds',raw[rows[:,0].astype(int)-1,0])]:
            a=rows[:,1];n=len(rows)
            for j in range(-1,n):
                keep=np.arange(n)!=j
                rs=stats.spearmanr(a[keep],s[keep]).statistic
                kt=stats.kendalltau(a[keep],s[keep]).statistic
                vals.append([mode,lab,0 if j<0 else int(rows[j,0]),keep.sum(),rs,kt])
    save('spearman','version outcome omitted n spearman kendall',vals)
if __name__=='__main__':run()
