"""Certificates for minimax linear functionals under unknown correlation.
Fraction f of EACH marginal variance known to be independent is hypothetical.
No inference on actual covariance from the same 10 observations.
"""
import numpy as np
from clock_network import array
from clock_io import write,require,G_W
def slope(f,t):
    """t>0: response per marginal sd, f in [0,1]. Returns scaled weights and a lower certificate."""
    require(0<=f<=1 and np.all(t>0),'range')
    v=np.sort(t)[::-1];a=1-f
    if f==0:
        threshold=v[0]
        z=np.where(t==v[0],1.,0.)
    else:
        for k in range(1,len(t)+1):
            threshold=a*v[:k].sum()/(f+a*k)
            if k==len(t)or threshold>=v[k]:break
        z=np.maximum(0,t-threshold)
    z=z/(t@z)
    d=np.sqrt(f*z@z+a*abs(z).sum()**2)
    # d*t = sqrt(f)*r + sqrt(1-f)*s, sum r^2 + max s^2 = 1.
    r=d*np.maximum(0,t-threshold)/np.sqrt(f) if f else np.zeros_like(t)
    s=d*np.minimum(t,threshold)/np.sqrt(a) if a else np.zeros_like(t)
    require(np.max(abs(np.sqrt(f)*r+np.sqrt(a)*s-d*t))<2e-11,'dual feasibility')
    require(abs(r@r+abs(s).max()**2-1)<4e-11,'dual norm')
    require(abs(z@t-1)<1e-12,'unit response')
    return z,d,r,s,threshold
def main():
    B,y,u,h=array()
    rows=[];cert=[]
    t=h/u
    v=np.sort(t)[::-1]
    f2=1-v[1]/v[0]
    for f in [0,.05,f2,.15,.25,.5,.75,.9,.95,.99,1]:
        z,d,r,s,a=slope(f,t)
        w=z/u
        rows.append(dict(known_independent_variance_share=f,threshold=a,active=sum(z>1e-10),
            optimal_rmse=d,estimate=w@y,minus_GR=w@y-G_W))
        for e,b in enumerate(B):
            i,j=np.argmax(b)+1,np.argmin(b)+1
            cert.append(dict(f=f,edge=f'{i}{j}',w=w[e],weight_of_single_slope=w[e]*h[e],r=r[e],s=s[e]))
    write('robust_slope',rows)
    write('robust_slope_certificate',cert)
    # graph lower witnesses, unstructured contrasts
    D=np.full((5,5),np.inf)
    np.fill_diagonal(D,0.)
    for b,x in zip(B,u):
        i,j=np.argmax(b),np.argmin(b)
        D[i,j]=D[j,i]=x
    for k in range(len(D)):D=np.minimum(D,D[:,k,None]+D[k,None,:])
    for i in range(len(D)):
        require(np.all(np.abs(B@D[:,i])<=u+1e-10),'edge bound')
    write('robust_contrast',[dict(reference=k+1,**{'x%d'%(i+1):v for i,v in enumerate(r)})for k,r in enumerate(D)])
    # deterministic stress test including ties and arbitrary scale ratios
    gen=np.random.default_rng(187341)
    for n in [2,5,10,24,127]:
        for m in range(51):
            t=np.ones(n)if not m else np.exp(gen.normal(size=n)*1.8)
            for f in [0.,.0001,.1,gen.random(),.98,1.]:slope(f,t)
    print('first transition',f2,'max robust edge bound saving',max(u-np.array([D[np.argmax(b),np.argmin(b)]for b in B])))
if __name__=='__main__':main()
