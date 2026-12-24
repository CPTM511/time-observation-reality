"""Compare entropy-only clock inversion with a microscopic independent
phase derivative. Names of columns carry the maximum over all ordered pairs.
"""
from pathlib import Path
import csv
import numpy as np
from itertools import combinations
from time import perf_counter
from scattering import cov,entropy,clocks,require
from jet_clocks import four,five
from robust_clocks import design,edge_matrix,factor

OUT=Path(__file__).parent/'results'
def write(name,rows):
    rows=list(rows)
    fields=list(dict.fromkeys(k for data in rows for k in data))
    with (OUT/(name+'.tsv')).open('w',encoding='utf-8',newline='') as fp:
        w=csv.DictWriter(fp,fields,delimiter='\t',lineterminator='\n')
        w.writeheader()
        for row in rows:w.writerow({k:(f'{v:.15g}'if isinstance(v,(float,np.floating))else v)for k,v in row.items()})
def cutpoints(m):
    return np.array([-8,-4,-1,2,5,9])*m//4

def derivative(C,m,cuts,order=4):
    def block(i,j):
        a,b=sorted((i+1+3*m,j+1+3*m))
        require(0<=a<b<=len(C),'boundary')
        return entropy(C[a:b,a:b])
    n=len(cuts)
    S=np.zeros((n,n))
    d2=np.zeros((n,n));d4=np.zeros_like(d2)
    for i,j in combinations(range(n),2):
        S[i,j]=S[j,i]=block(cuts[i],cuts[j])
        for a,b in [(i,j),(j,i)]:
            w,h=cuts[a],cuts[b]
            d2[a,b]=m/2*(block(w+1,h)-block(w-1,h))
            if order>=4:
                d4[a,b]=4*d2[a,b]/3-m/12*(block(w+2,h)-block(w-2,h))
    return S,d2,d4

def invert(S,D):
    """Receives no Hamiltonian/thermal parameters except central charge 1."""
    ans={}
    try:
        y,d,k,res=four(S[:4,:4],D[:4,:4],1)
        ans.update(status4='ok',k4=k,radar4=2*d*y[:,None],N4=y/y[0],res4=res)
    except (ValueError,OverflowError)as err:ans['status4']=str(err)
    try:
        v,gap,res=five(D[:5,:5])
        ans.update(status5='ok',gap5=gap,N5=v)
    except (ValueError,OverflowError)as err:ans['status5']=str(err)
    edges,B,P=design(len(D))
    v,gap,res=factor(P@edge_matrix(D,edges))
    ans.update(status6='ok',gap6=gap,res6=res)
    if gap<1e-13 or min(v)<=0:ans['status6']='inadmissible'
    else:ans['N6']=v/v[0]
    return ans
def rel(A,B):
    mask=~np.eye(len(A),dtype=bool)
    return np.max(abs(A[mask]/B[mask]-1))
def evaluate(guess,truth,radar):
    out={}
    for z,v in guess.items():
        if z=='radar4':
            out['err_radar4']=rel(v,radar[:4,:4])
            out['radar03']=v[0,3]
        elif z[0]=='N':
            u=v/truth[:len(v)]
            out['err_'+z]=max(u)/min(u)-1
            out[z+'_0_over_2']=v[0]/v[2]
        else:out[z]=v
    return out

def case(m,delta,k,hot=1.2,flip=False,factor_q=16,order=16):
    cfg={'m':m,'delta':delta,'k':k,'hot':hot,'flip':int(flip)}
    cuts=cutpoints(m)
    a,b=hot,k*hot
    C,info=cov(m,delta,b if flip else a,a if flip else b,factor_q,order=order)
    require(max(info[t] for t in ['completeness','H_moment','half','hermiticity','flow_resid'])<2e-12,'quadrature')
    S,d2,d4=derivative(C,m,cuts)
    q2,q4=invert(S,d2),invert(S,d4)
    truth,radar,cont=clocks(m,delta,cuts)
    ref={'ref_N02':truth[0]/truth[2],'ref_radar03':radar[0,3],
        'phase_vs_integral':rel(radar,cont)}
    rows=[{**cfg,**ref,'order':o,**evaluate(q,truth,radar)}for o,q in ((2,q2),(4,q4))]
    data=[{**cfg,'i':i,'j':j,'S':S[i,j],'d_i_2':d2[i,j],'d_j_2':d2[j,i],
           'd_i_4':d4[i,j],'d_j_4':d4[j,i],'ref_i':truth[i],'ref_j':truth[j],
           'ref_radar_ij':radar[i,j],'ref_radar_ji':radar[j,i],
           'ref_cont_ij':cont[i,j]}for i,j in combinations(range(len(cuts)),2)]
    return rows,{**cfg,**info},data

if __name__=='__main__':
    import sys
    params=[(int(m),.35,.4)for m in sys.argv[1:]]
    if not params:
        params=[(m,a,k)for a,k in [(0.,.4),(.35,.4),(.55,.4),(.35,0.),(.35,.8),(.35,.95),(.35,1.)]
                         for m in (4,8,12,16,24,32,48,64)]
        params+=[(m,.35,.4,1.2,True)for m in (8,24,64)]
    t0=perf_counter()
    results=[];checks=[];inputs=[]
    for i,par in enumerate(params):
        out,info,data=case(*par)
        results+=out;checks.append(info);inputs+=data
        if i%8==7 or len(sys.argv)>1 or i+1==len(params):
            w=out[-1]
            print(par,[f'{w[t]:.4g}' if t in w else '-'for t in ('err_N4','err_radar4','err_N5','err_N6','phase_vs_integral')],round(perf_counter()-t0,1),flush=True)
    if len(sys.argv)==1:
        write('micro',results);write('scatter_checks',checks);write('micro_inputs',inputs)
