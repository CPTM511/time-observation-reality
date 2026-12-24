"""Second continuous-aperture check. Chebyshev interpolation with a Taylor error bound, plus
boxes and a Hessian bound. No optimizer. Floating point with a cushion, not a formal interval proof.
"""
from jet_audit import *
from scipy.fft import dctn
from numpy.polynomial.chebyshev import chebval2d
def cheb(k,a,R,H,nu=96,nv=64):
    t=np.cos(math.pi*np.arange(nu+1)/nu)
    u=np.cos(math.pi*np.arange(nv+1)/nv)
    # bound Taylor-polynomial error along each axis (interpolation norm <=2n+2)
    dx,dy=np.max(abs(k),axis=0)*[R,H]
    err=np.sum(abs(a))*float((2*nu+3)*dx**(nu+1)/float(math.factorial(nu+1))+
         (2*nu+2)*(2*nv+3)*dy**(nv+1)/float(math.factorial(nv+1)))
    assert err<1e-9
    Z=np.zeros((len(t),len(u)))
    for j in range(0,len(a),5000):
        sl=slice(j,j+5000)
        Z+=((np.exp(1j*R*np.outer(t,k[sl,0]))*a[sl])@np.exp(1j*H*np.outer(k[sl,1],u))).real
    V=dctn(Z,type=1)/(nu*nv);V[[0,-1]]*=.5;V[:,[0,-1]]*=.5
    # Reduce arithmetic by discarding terms of total absolute size below 1e-10
    ix,iy=np.nonzero(abs(V)>1e-14)
    if len(ix):V=V[:max(ix)+1,:max(iy)+1]
    d2=np.sum((abs(a)[:,None])*k*k,axis=0)
    return V,d2
def upper(V,d2,R,H,beta):
    # split the sky into boxes, retain only boxes whose corners and interpolation error may exceed incumbent
    x=np.linspace(-R,R,round(R*4)+1)
    y=np.linspace(-H,H,round(H*4)+1)
    z=np.polynomial.chebyshev.chebgrid2d(x/R,y/H,V)-beta*x[:,None]
    corner=np.maximum.reduce([z[:-1,:-1],z[1:,:-1],z[:-1,1:],z[1:,1:]])
    v=z.max()
    dx=x[1]-x[0];dy=y[1]-y[0]
    e=d2@np.array([dx*dx,dy*dy])/8
    i,j=np.nonzero(corner+e+1e-8>=v)
    X=x[i];Y=y[j]
    while e>1.e-6:
        # each retained rectangle provides its four children with corners at 9 points
        dx/=2;dy/=2;e/=4
        XX=X[:,None]+dx*np.repeat([0,1,2],3)
        YY=Y[:,None]+dy*np.tile([0,1,2],3)
        J,idx=np.unique(np.column_stack([XX.ravel(),YY.ravel()]),axis=0,return_inverse=True)
        S=chebval2d(J[:,0]/R,J[:,1]/H,V)-beta*J[:,0]
        v=max(v,S.max())
        z=S[idx].reshape(-1,3,3)
        q=np.maximum.reduce([z[:,:-1,:-1],z[:,1:,:-1],z[:,:-1,1:],z[:,1:,1:]])
        m,i,j=np.nonzero(q+e+1.e-8>=v)
        if not len(m):break
        X=X[m]+dx*i;Y=Y[m]+dy*j
    return v+e+5e-8
def joint(R):
    j=read('jet_union'+str(R))
    H=R/2
    worst=[]
    for o,r in enumerate(j['rows']):
        L=rebuild(R,r)
        q=[cheb(d[0],v,R,H)for v,d in zip(L,data)]
        s=0
        for i,(k,y,w,f,amp,a)in enumerate(data):
            profile=sum(p['scale']*p['ratio'][i]*synth(k,p['light'][i]) for p in r['parts'])
            xx=abs(k)@[R,H]
            B=np.cos(np.minimum(xx,math.pi/2))
            B[xx>=math.pi/2]=0
            P=w*B/(w@B**2)
            s+=sum(abs(w*np.conj(f-profile)-P*r['adjust'])**2/w)
        for t,beta in zip(j['endpoints'][o:o+2],r['slope']):
            co=[0.,1.]if t==0 else [1.,0.] if t=='inf' else [1.,1./t] if t>1. else [t,1.]
            b=beta/math.sqrt(s)
            assert b>=0
            su=0
            for u,(V,d2) in zip(co,q):
                su+=u*upper(V,d2,R,H,b/u) if u>0 else b*R
            worst.append(su)
    return worst
def fixed():
    out=[]
    for r in read('jet_exchange'):
        R=r['R'];H=r['H'];c=r['slope']
        u=0;s=0;v=c*r['cap'];mean=0
        for (k,y,w,f,amp,a),ep in zip(data,r['epochs']):
            p=ep['points']
            assert all(q[2]>=0 and abs(q[0])<=R and abs(q[1])<=H for q in p)
            assert abs(sum(q[2]for q in p)-1)<1.e-10
            mean+=sum(q[0]*q[2]for q in p)
            z=f-synth(k,p)
            C=w*z.conj()
            s+=w@abs(z)**2
            u+=(C@f).real
            W,d2=cheb(k,C,R,H)
            v+=upper(W,d2,R,H,c)
        assert mean<=r['cap']+1.e-10
        assert abs(s**.5-r['D'][1])<1.e-6
        out.append((u-v)/s**.5-r['D'][0])
    return out
if __name__=='__main__':
    out=dict(fixed=fixed(),intervals=[joint(R)for R in (4,6)])
    print(json.dumps(out))
