"""Retrospective uncertainty audit of the only positive all-readout candidate.
Twirl Z_A Z_B. Random signs can be integrated out exactly. No
tomographic margin is asserted to be a measured tilted setting."""
from pair_screen import get,getm,full,classical,save
import numpy as np
from scipy.stats import beta,chi2_contingency,binomtest
from scipy.special import ellipeinc,ellipkinc
from itertools import product
from math import log,sqrt,asin
def tight(v,r,d):
    L=r*r+d*d
    if L>=1 or v*v+d*d>=1:return None
    return v-full(r,d)
def many(r,d):
    R=np.hypot(r,d);r0=np.minimum(1.,r);R0=np.minimum(1.,R)
    f=r0/R
    h=np.arcsin(R0)
    return np.sqrt((1-R0*R0)*(1-r0*r0))+R0*(ellipeinc(h,f*f)-(1-f*f)*ellipkinc(h,f*f))
def cp(m,N,alpha):
    y=round((1+m)*N/2)
    assert abs(2*y/N-1-m)<1e-8
    a=beta.ppf(alpha/2,y,N-y+1)if y else 0.
    b=beta.ppf(1-alpha/2,y+1,N-y)if y<N else 1.
    return 2*a-1,2*b-1
def vc(A,B,zz,C):
    # basis ++,+-,-+,-- with A negative sign
    x,y,z,w=C.ravel()
    diag=np.array([(1-a*A+b*B+a*b*zz)/4 for a,b in product([1,-1],repeat=2)])
    t=np.diag(diag).astype(complex)
    t[0,3]=(x-w-1j*(y+z))/4;t[1,2]=(x+w+1j*(y-z))/4
    t[3,0]=t[0,3].conjugate();t[2,1]=t[1,2].conjugate()
    return t
def grouped(Z,W,i,j):
    A,B=Z[:,:,i],Z[:,:,j]
    yl,yr=W[:,i],W[:,j]
    getv=lambda u,t:((yl==u)&(yr==t))
    # sufficient counts after the parity twirl, not weighted averages of settings
    groups=[];test=[]
    def add(name,m):
        a=np.array([(z>0).sum()for z in m])
        t=np.array([a,m.shape[1]-a]).T
        test.append([name,len(a),*chi2_contingency(t,correction=False)[:3]])
        return t.sum(0)
    for n,a in [('path',A),('marker',B)]:
        w=(yl if n=='path'else yr)
        for k in 'XYZ':
            add(n+'_'+k,a[w==k])
    for v in 'XY':
        for w in 'XY':
            l=getv(v,w)
            groups.append((v+w,add(v+w,A[l]*B[l])))
    groups.append(('ZI',add('ZI',A[(yl=='Z')&(yr!='Z')])))
    groups.append(('IZ',add('IZ',B[(yr=='Z')&(yl!='Z')])))
    use=getv('Z','Z')
    add('ZZcorr',A[use]*B[use])
    g=lambda u,v:((u<0).astype(int)*2+(v<0).astype(int))
    aa=np.array([np.bincount(g(h,k),minlength=4)for h,k in zip(A[use],B[use])])
    groups.append(('ZZ',aa.sum(0)))
    test.append(['ZZjoint',3,*chi2_contingency(aa,correction=False)[:3]])
    return groups,test
def plugprob(A,B,zz,C):
    return [np.array([(1+x)/2,(1-x)/2]) for x in [*C.ravel(),-A,B]]+[np.diag(vc(A,B,zz,C)).real]
def from_counts(sheet):
    means=[2.*x[:,0]/x.sum(1)-1 for x in sheet[:6]]
    C=np.stack(means[:4],axis=1).reshape(-1,2,2)
    both=sheet[-1]
    v=1.-2.*(sheet[4][:,0]+both[:,0]+both[:,1])/9000
    r=-1.+2.*(sheet[5][:,0]+both[:,0]+both[:,2])/9000
    zz=2*(both[:,0]+both[:,3])/3000-1
    return v,r,zz,C
def run():
    t,Z,W=list(get())[1];assert t==1 and Z.shape[:2]==(27,1000)
    i,j=19,18
    x,y=getm(Z,W)
    groups,ht=grouped(Z,W,i,j);assert sum(u.sum()for k,u in groups)==27000
    counts=[u[None,:]for k,u in groups]
    v,r,h,C=[z[0]for z in from_counts(counts)]
    assert np.isclose(v,-x[i])and np.isclose(r,x[j])and np.allclose(C,y[i,j])
    obs=v-many(r,np.linalg.norm(C,2))
    assert abs(obs-tight(v,r,np.linalg.norm(C,2)))<1.e-11
    save('homogeneity','term groups chi2 nominal_p dof',ht)
    print('moments',v,r,h,C,obs)
    for d in [np.linalg.norm(C[0]),np.linalg.norm(C[1]),np.linalg.norm(C,2)]:
        print('gap',d,tight(v,r,d),v-classical(r,d))
    lo=[]
    for a in [.05,.01/(160+4*8*133)]:
        tabs=[cp(m,n,a) for m,n in zip([v,r,*C.ravel(),h],[9000,9000,3000,3000,3000,3000,3000])]
        def floor(ab):return max(0.,ab[0],-ab[1])
        a0,b0=map(floor,tabs[:2])
        l=np.array(tabs[2:6]).reshape(2,2,2)
        c0=np.maximum(l[:,:,0],np.minimum(0,l[:,:,1]))
        # a lower bound on the largest singular value via a norm ball
        widest=np.maximum(abs(l[:,:,0]-C),abs(l[:,:,1]-C))
        d0=max(0.,np.linalg.norm(C,2)-np.linalg.norm(widest),max(np.linalg.norm(c0,axis=1)))
        lo.append([a,a0,b0,d0,tight(a0,b0,d0)])
        print(lo[-1])
    save('confidence','alpha Vlow rlow Dlow gaplow',lo)
    rng=np.random.default_rng(27992203);rep=100000
    direct=[];summ=[];modeldata=[];sets=[]
    for model,V,B,H,T in [('plug',v,r,h,C),('other',.974,r,h,.935*C)]:
        M=vc(V,B,H,T)
        mine=np.linalg.eigvalsh(M)[0]
        pt=M.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        eig=np.linalg.eigvalsh(pt)[0]
        assert mine>0.
        s=np.linalg.norm(T,2);g=V-many(B,s)
        if model=='other':assert g<0.
        modeldata.append([model,V,B,H,*T.ravel(),mine,eig,g])
        probs=plugprob(V,B,H,T)
        table=[]
        for (k,n),p in zip(groups,probs):
            assert np.allclose(p.sum(),1)and min(p)>0
            for j1,(c,mu)in enumerate(zip(n,p)):
                a=binomtest(c,n.sum(),mu).pvalue
                direct.append([model,k,j1,n.sum(),c,mu,n.sum()*mu,a])
            table.append(rng.multinomial(n.sum(),p,size=rep))
        bv,br,bh,bC=from_counts(table)
        for axis,d in [('X',np.linalg.norm(bC[:,0,:],axis=1)),('opt',np.linalg.norm(bC,axis=(1,2),ord=2))]:
            gap=bv-many(br,d)
            assert (br*br+d*d<1).all()
            bad=np.count_nonzero(bv*bv+d*d>=1.)
            left,right=np.quantile(gap,[.025,.975])
            hit=np.sum(gap>=obs)
            summ.append([model,axis,rep,gap.mean(),gap.std(),left,right,int(hit),hit/rep,int(bad)])
            print(summ[-1])
        # check PSD, retain even the non-PSD plug-in points in the sampling statistic
        dg=np.array([(1-a*bv+b*br+a*b*bh)/4 for a,b in product([1,-1],repeat=2)])
        a,b,c,d=bC.transpose(1,2,0).reshape(4,-1)
        ok=(dg.min(0)>=0)&(16*dg[0]*dg[3]>=(a-d)**2+(b+c)**2)&(16*dg[1]*dg[2]>=(a+d)**2+(b-c)**2)
        sets.append([model,rep,ok.sum(),int((ok&(gap>=obs)).sum()),min(q[-1]for q in direct if q[0]==model)])
    print(modeldata[-1],sets)
    save('moment_models','model V r zz xx xy yx yy min_eig partial_transpose gap',modeldata)
    save('twirl_counts','model term cell N measured probability expected nominal_p',direct)
    save('sampling','model path repeats mean sd q025 q975 tail fraction outside',summ)
    save('sample_psd','model repeats psd psd_tail min_cell_p',sets)
if __name__=='__main__':run()
