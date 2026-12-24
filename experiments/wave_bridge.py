"""Search for two additional clocks along an existing incidence. Synthetic only."""
import numpy as np
from vacuum_audit import read
W,N,F=read()
labels=list(W);X=np.array(list(W.values()))/N;Y=np.array([F[k] for k in W])
def rays(A,D,B,C,eta=1.e-4,p=1.,sign=1.):
    # normalize x drift, y drift, and slack of the outer interval
    a,v0,x0,y0=A
    d,v3,x3,y3=D
    delta=d-a;U=d**7-a**7
    ux=(x3-x0)/delta;uy=(y3-y0)/U
    S=v3-v0-(x3-x0)*ux-(y3-y0)*uy
    r=B-a;s=C-B;t=d-C
    # p=AB slope, q=CD slope
    q=-1/p;g=(r*p+t*q)/delta
    norm=np.sqrt(S/(r*p*p+t*q*q+(1+2*eta)*s-g*g*delta))
    def event(i,xi,vi):
        w=(i-a);h=i**7-a**7
        x=(xi-w*g)*norm
        v=(vi-2*xi*g+g*g*w)*norm**2
        return np.array([i,v0+v+2*ux*x+ux**2*w+uy**2*h,x0+x+ux*w,y0+uy*h]).T
    P=event(B,r*p,r*p*p+s*eta)
    Q=event(C,r*p,r*p*p+s*(1+eta))
    return P,Q
def edges(A):
    du,V,dx,dy=(A[:,None,:]-X).transpose(2,0,1)
    Q=du*V-dx**2-dy**2*du/(A[:,0,None]**7-X[:,0]**7)
    return np.where(Q>0,np.sign(du),0).astype(int)
def fe(x):
    y=(x[:,None,:]-Y);q=y[:,:,0]**2-(y[:,:,1:]**2).sum(axis=-1)
    return np.where(q>0,np.sign(y[:,:,0]),0).astype(int)
def rank(A,B,C,D):
    def tau(E,H):
        du,V,x,y=(H-E).T
        return (V-x*x/du-y*y/(H.T[0]**7-E.T[0]**7))*(H.T[0]**5-E.T[0]**5)/5
    return (tau(A,D)*tau(B,C)/(tau(A,C)*tau(B,D)))**.5
def main():
    g=np.random.default_rng(142)
    h=g.uniform(0,1,(6000,2))
    h.sort(axis=1);p=g.uniform(-4,4,len(h));p=np.sign(p)*np.exp(np.abs(p)-2)
    best=1
    for i in [2,4,5,1,3,0]:
        for j in np.argsort(-X[:,0]):
            if j<6 or str(i+1) not in labels[j]:continue
            A=X[i];D=X[j];B,C=(A[0]+h*(D[0]-A[0])).T
            R,T=rays(A,D,B,C,p=p)
            s=rank(A,R,T,D)
            z=np.where(s>best)[0]
            if not len(z):continue
            re,se=edges(R[z]),edges(T[z])
            cond=(np.count_nonzero(re,axis=1)==2)&(np.count_nonzero(se,axis=1)==2)
            if not np.any(cond):continue
            f=np.linspace(.0001,.9999,1000)[:,None]
            Ft=Y[i]+f*(Y[j]-Y[i])
            hits=np.where(np.count_nonzero(fe(Ft),axis=1)==2)[0]
            if len(hits)<2:continue
            z=z[cond];k=z[s[z].argmax()];best=s[k]
            print(i,labels[j],best,h[k],p[k],f[hits[0]],f[hits[-1]],R[k],T[k],flush=True)
if __name__=='__main__':main()
