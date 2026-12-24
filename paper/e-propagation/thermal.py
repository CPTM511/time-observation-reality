"""Controlled temperature changes at a fixed microscopic Hamiltonian.
Endpoint derivatives are per scaled distance j/m. Relative log-temperature
is stepped symmetrically; both positive-temperature baths are in equilibrium.
"""
from itertools import combinations,permutations
from math import exp,log,tanh,sinh
import numpy as np
from scipy.optimize import brentq
from scattering import require,cov,clocks,entropy
from microscopic import derivative,cutpoints,write
from jet_clocks import invert as fi,lsc
import time

def h(w):
    if w<=.002:
        z=w*w
        return z*(1/3-z/45+2*z*z/945)
    return w/tanh(w)-1
def known(y,d):
    if y<=0 or d==0:return np.nan
    w=fi(0.,3*y)
    return abs(2*h(w)/(3*d))
def change(y,d,g):
    if d==0 or g<=0:return np.nan
    return abs(2*g/d)
def triple(y,d,d2):
    if y<=0 or d*d2<=0 or not 2<d2/d<4:return np.nan
    ratio=d2/d
    try:z=brentq(lambda z:h(2*z)/h(z)-ratio,1e-6,1e6)
    except ValueError:return np.nan
    return abs(2*y*h(z)/(d*lsc(z)))

def observations(m,p,u,cuts,full):
    C,check=cov(m,p,u,u)
    require(max(check[t]for t in ('completeness','H_moment','half','flow_resid'))<2e-12,'spectral')
    if full:return derivative(C,m,cuts)
    S=np.zeros((len(cuts),len(cuts)))
    for i,j in combinations(range(len(cuts)),2):
        S[i,j]=S[j,i]=entropy(C[1+3*m+cuts[i]:1+3*m+cuts[j],1+3*m+cuts[i]:1+3*m+cuts[j]])
    return S

def summary(rows):
    first=rows[0]
    tab={k:first[k]for k in ('m','delta','hot','meshOrder')}
    for key in ['clock','known','unscaled','suscept','scale10','scale5','warm_pair','warm_clock']:
        F=[]
        for row in rows:
            truth=row['N_ratio']if key in ('clock','warm_clock') else row['radar']
            v=row[key]
            if np.isfinite(v) and v>0:F.append(abs(v/truth-1))
        tab['valid_'+key]=len(F)
        tab['max_'+key]=max(F)if len(F)==len(rows)else np.inf
    tab['pulse_ref_cont']=max(abs(row['radar']/row['radar_cont']-1)for row in rows)
    return tab
def parameter(m,p,hot):
    cuts=cutpoints(m)
    S0,d2,d4=observations(m,p,0,cuts,True)
    S1,a2,a4=observations(m,p,hot,cuts,True)
    S2,b2,b4=observations(m,p,2*hot,cuts,True)
    def log_change(x,step):
        left,right=[observations(m,p,x*exp(t),cuts,False)for t in (-step,step)]
        return (right-left)/(2*step)
    g10=log_change(hot,.01)
    g5=log_change(hot,.005)
    gdouble=log_change(2*hot,.005)
    N,radar,opt=clocks(m,p,cuts)
    groups=[]
    for order,B,X,Z in [(2,d2,a2,b2),(4,d4,a4,b4)]:
        D=X-B;E=Z-B;W=Z-X
        rows=[]
        for i,j in permutations(range(6),2):
            y=S1[i,j]-S0[i,j]
            row=dict(m=m,delta=p,hot=hot,meshOrder=order,i=i,j=j,N_ratio=N[i]/N[j],
                radar=radar[i,j],radar_cont=opt[i,j],S0=S0[i,j],S1=S1[i,j],S2=S2[i,j],
                d0=B[i,j],d1=X[i,j],d2=Z[i,j],g01=g10[i,j],g005=g5[i,j],g2=gdouble[i,j],
                clock=-D[j,i]/D[i,j],known=known(y,D[i,j]),unscaled=triple(y,D[i,j],E[i,j]),
                suscept=abs(4*y/D[i,j]),scale10=change(y,D[i,j],g10[i,j]),scale5=change(y,D[i,j],g5[i,j]),
                warm_pair=change(S2[i,j]-S1[i,j],W[i,j],gdouble[i,j]-g5[i,j]),warm_clock=-W[j,i]/W[i,j])
            rows.append(row)
        groups.append(rows)
    return groups

if __name__=='__main__':
    base=[(m,p,1.2)for p in (0,.35,.55)for m in (4,8,12,16,24,32,48,64)]
    extra=[(m,p,r)for p in (.22,.47)for r in (.3,.9,1.7)for m in (12,24,48,64)]
    rows=[];tables=[];t=time.perf_counter()
    for m,p,r in base+extra:
        for group in parameter(m,p,r):
            rows+=group
            tab=summary(group)
            tables.append(tab)
        if m in (4,64):print(m,p,r,*(f"{tab['max_'+z]:.4g}"for z in ('clock','known','unscaled','scale5','warm_pair','warm_clock')),round(time.perf_counter()-t,1),flush=True)
    write('two_site_summary',tables)
    write('two_site',rows)
