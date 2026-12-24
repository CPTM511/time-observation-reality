"""Reference harmonics and conditional bounds applied to the *reported panels*.
Distance in bars is a deterministic sensitivity calculation, not a statistical test."""
from atomic import *

def bar_radius(test):
    if test(0.):return 0.
    lo,hi=0.,1.
    while not test(hi):
        lo=hi;hi*=2
        assert hi<2**12
    for _ in range(52):
        mid=(hi+lo)/2
        if test(mid):hi=mid
        else:lo=mid
    return hi

def radial(z,p,L,M,Q,err):
    # Coefficients L and M refer to the first/second harmonic read with the external reference.
    # Put A=2*z, B=2*p, K=4*Q.
    ez,ep,eL,eM,eQ=err
    def intervals(r):
        def clip2(a,s):
            return max(1e-20,2*(a-r*s)),min(1.,2*(a+r*s))
        amin,amax=clip2(z,ez)
        bmin,bmax=clip2(p,ep)
        u0=max(0.,L-eL*r)/np.sqrt(amax)
        u1=min(1.,(L+eL*r)/np.sqrt(amin))
        v0=max(0.,M-eM*r)/np.sqrt(bmax)
        v1=min(1.,(M+eM*r)/np.sqrt(bmin))
        return u0,u1,v0,v1
    def extra(r,mode):
        u0,u1,v0,v1=intervals(r)
        if u0>u1 or v0>v1:return False
        if mode=='any':return v1>=2*u0**2-1.
        if mode=='gauss':return v1>=u0**4 and v0<=u1**4
        if mode=='mix':return v1>=u0**4 and v0<=u1
        if mode=='divisible':return v1>=u0**4
        raise ValueError(mode)
    def internal(r,mode):
        a0,a1=max(0.,2*(z-ez*r)),min(1.,2*(z+ez*r))
        b0,b1=max(0.,2*(p-ep*r)),min(1.,2*(p+ep*r))
        k0,k1=max(0.,4*(Q-eQ*r)),4*(Q+eQ*r)
        if mode=='aligned':return k0<=a1*np.sqrt(b1) and k1>=a0*np.sqrt(b0)
        if mode=='fixed':return k0<=a1*np.sqrt(b1)
        if mode=='variable':return k0<=min(a1,np.sqrt(a1*b1))
        if mode=='local_product':return b0<=.25 and k0<=min(a1/2,np.sqrt(a1*min(.25,b1)))
        raise ValueError(mode)
    return ([bar_radius(lambda r:extra(r,m))for m in ('any','gauss','mix','divisible')]
            +[bar_radius(lambda r:internal(r,m))for m in ('aligned','fixed','variable','local_product')])

def run():
    names=['4b_gray','4b_blue','4a_gray','4a_blue','4c_blue']
    curves=[panel(n) for n in names];ts=curves[0][0]
    assert all(np.array_equal(ts,item[0]) for item in curves)
    ls=[];boxes=[]
    for i in np.argsort(ts):
        z,p,L,M,Q=[float(a[1,i]) for a in curves]
        se=[float(a[2,i]) for a in curves]
        r=radial(z,p,L,M,Q,se)
        A,B,K=2*z,2*p,4*Q
        u,v=L/np.sqrt(A),M/np.sqrt(B)
        crit=K/(A*np.sqrt(B))
        valid=0<=A<=1 and 0<=B<=1 and abs(K)<=min(A,np.sqrt(A*B))
        var=max(0.,K*K/B-A*A) if valid else ''
        ls.append([ts[i]/1e3,A,B,K,L,M,u,v,u**4,crit,int(valid),var])
        boxes.append([ts[i]/1e3,*r])
    write('references','t_s A B K L M u v gaussian predicted_cos valid_variable min_var',ls)
    write('radii','t_s any_phase Gaussian Gaussian_mix ID_floor aligned_internal free_internal varying_internal varying_separable',boxes)
    print('maxima',np.max(boxes,axis=0))
    rows=[]
    for name in ['4b_blue','4b_purple']:
        t,f,e=panel(name)
        for i in np.argsort(t,kind='stable'):
            y,s=f[i],e[i]
            rows.append([name,i+1,t[i]/1000,y,s,(y-1/8)/s,(y-3/8)/s,max(0.,8*y-3),
                         max(0,(y-3/8)/(1.-3/8))])
    print('counts',[sum(row[c]>t for row in rows)for c in [5,6]for t in [0,1,2,3]])
    write('joint','series source_id sec P SEM bars_above_1_8 bars_above_3_8 phase_moment_budget_needed weight_lower',rows)

def extremal():
    # Exact finite constructions for the claimed moment sets. Stochastic parameters seed 41624.
    rg=np.random.default_rng(41624);rows=[]
    for j in range(200):
        A,B=rg.uniform(.01,1.,size=2)
        Kmax=min(A,np.sqrt(A*B))
        K=Kmax*rg.uniform(-1.,1.) if j%3 else Kmax
        if abs(K)<=A*np.sqrt(B):
            X=np.array([A]);Y=np.array([np.sqrt(B)])
            W=np.array([1.]);c=K/(A*np.sqrt(B))
        else:
            X=np.array([0.,K*K/(A*B)])
            Y=B*X/abs(K)
            W=np.array([1.-A/X[1],A/X[1]]);c=np.sign(K)
        assert max(X.max(),Y.max(),W.max(),abs(c))<=1.+1e-12
        assert min(min(X),min(Y),min(W))>=-1e-12
        residual=max(abs(W@X-A),abs(W@(Y**2)-B),abs(W@(X*Y)*c-K),
                     abs(W@((X-A)**2)-max(0.,K*K/B-A*A)))
        assert residual<1.e-12
        u=rg.random()
        v=rg.uniform(max(0.,2*u*u-1),1.)
        alpha=(v-2*u*u+1)/(2-2*u*u)
        wt=np.array([(1.-alpha)/2,(1.-alpha)/2,alpha*(1+u)/2,alpha*(1-u)/2])
        angles=np.array([np.arccos(u),-np.arccos(u),0,np.pi])
        phase=max(abs(np.exp(1j*k*angles)@wt-t)for k,t in [(1,u),(2,v)])
        assert phase<1e-12
        rows.append([j,A,B,K,len(W),residual,u,v,phase])
    write('constructions','trial A B K support moment_error u v phase_error',rows)

if __name__=='__main__':run();extremal()
