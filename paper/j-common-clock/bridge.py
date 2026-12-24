"""Finite phase masks for the static response versus packet dispersion."""
from itertools import product
from math import comb,pi
from pathlib import Path
import csv
import numpy as np
from spectrum import solve

root=Path(__file__).parent/'results'
root.mkdir(exist_ok=True)

def report(file,cols,rows):
    with (root/(file+'.csv')).open('w',encoding='utf-8',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n');w.writerow(cols.split())
        for r in rows:
            assert len(r)==len(cols.split())
            w.writerow([format(t,'.11g') if isinstance(t,(float,np.floating)) else t for t in r])
    print(file,len(rows),flush=True)

def correlation(pos,w=pi/2):
    d=pos[:,None]-pos[None,:]
    a=(w/pi)*np.sinc(w/pi*d)
    if w==pi/2:a[((d%2)==0)&(d!=0)]=0.
    return a

def modular(n):
    S,gap,Q=solve(n,True)
    block=np.array([[float(Q[i,j])/n for j in range(Q.ncols())] for i in range(Q.nrows())])
    g=np.zeros((n,n));g[::2,1::2]=block;g[1::2,::2]=block.T
    return g

def parity_masks(n,pos,support,g):
    """Four equally likely settings. Non-active sites stay unmodified."""
    phase=np.exp(1j*np.angle(g))
    r=np.clip(abs(g),0.,1.)
    for a,b in product((-1,1),repeat=2):
        z=np.ones(n,dtype=complex)
        z[support]=phase*(a*r+1j*np.where(pos[support]%2==0,b,a*b)*np.sqrt(1-r*r))
        yield z

def contrast(pos,f,k,order,read):
    """Read only 4*(order+1) scalar costs. The kernel is not an input."""
    idx=np.flatnonzero(abs(f)>0)
    d=pos[idx]
    W=d.max()-d.min()
    if W==0:return 0.,0.
    y=(d-d.min())/W
    a=1-y+1j*y
    s=abs(f[idx]).max()
    w=f[idx]*np.exp(1j*k*d)/s
    values=[]
    for l in range(order+1):
        g=w*a**l*a.conj()**(order-l)
        c=(-1)**(order-l)*comb(order,l)/(2**order)
        vals=[read(z) for z in parity_masks(len(f),pos,idx,g)]
        values.append(c*np.mean(vals))
    return pi*s*s*W**order*sum(values),pi*s*s*W**order

def analytic(G,pos,psi,order):
    d=pos[None,:]-pos[:,None]
    return np.vdot(psi,(G*((1j*d)**(order-1)))@psi).real

def operator_read(G,C):
    def read(z):
        return np.trace(G@(z[:,None]*C*z.conj()[None,:]-C)).real
    return read

def fast_read(G,C):
    K=G*C
    def read(z):
        # scalar change tr(G D C D^dagger) - tr(G C)
        return np.vdot(z,K@z).real-K.sum()
    return read

def raw():
    rng=np.random.default_rng(17019)
    results=[]
    for n in [5,8,9,13,20,41]:
        for case in range(10):
            # Also test noncontiguous windows and phases supported on a strict subset.
            pos=np.arange(n) if case<5 else np.sort(rng.choice(2*n,n,replace=False))
            C=correlation(pos)
            if case<5:
                G=modular(n)
            else:
                G=rng.normal(size=(n,n))
                G=(G+G.T)/np.sqrt(n)
            odd=G*((pos[:,None]-pos[None,:])%2)
            f=rng.normal(size=n)+1j*rng.normal(size=n)
            if case%2==1:f[rng.choice(n,n//3,replace=False)]=0.
            f/=np.linalg.norm(f)
            k=rng.uniform(-pi,pi)
            ψ=f*np.exp(1j*(k+pi/2)*pos)
            for r in [1,2,3,4]:
                m,w=contrast(pos,f,k,r,operator_read(G,C))
                y=analytic(odd,pos,ψ,r)
                ref=analytic(G,pos,ψ,r)
                assert abs(m-y)<2.e-12*max(1,w),(m,y)
                results.append([n,case,r,k,m,y,ref,w,abs(m-y),abs(m-ref)])
    report('masks','size case order k masked odd_kernel full_kernel noise_factor err err_full',results)
    print('err deamplified',max(row[-2]/row[-3] for row in results),'max E,V',max(row[-2]for row in results if row[2]<=2))

def extremes():
    rows=[]
    for d in [1,3,9,25,101]:
        pos=np.array([0,d])
        for r in [1,2]:
            f=np.array([1,(-1j)**r])/np.sqrt(2)
            for eta in [0.,1e-7]:
                G=np.array([[0,.3],[.3,0]])
                C=correlation(pos)
                calls=[0]
                def read(z):
                    # Equal-sign disturbance for the four masks of each group
                    ell=calls[0]//4
                    calls[0]+=1
                    return fast_read(G,C)(z)+eta*(-1)**(r-ell)
                uy,amp=contrast(pos,f,0,r,read)
                ref=analytic(G,pos,f*np.exp(1j*pi/2*pos),r)
                assert abs(uy-ref-amp*eta)<3.e-12
                rows.append([d,r,calls[0],eta,uy,ref,uy-ref,amp*eta])
    report('amplification','W order responses eta read truth error exact_error',rows)

if __name__=='__main__':
    raw()
    extremes()
