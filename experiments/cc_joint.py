"""Joint convex projection of age windows and BAO, no replacement of a window by a point.
All numbers conditional on the two observation models and post-selection.
"""
from bao_master import Manager
from bao_support import History,simplify,step,integral
from math import log1p,sqrt,exp
from pathlib import Path
from scipy.stats import chi2
import numpy as np,scipy.sparse as sp, scipy.linalg as sl,clarabel
import json,sys
root=Path(__file__).resolve().parent
class Joint(Manager):
    def __init__(self,name='two',factor=1.,bias=0.,ab=(-2,1)):
        super().__init__(ab)
        Q=json.loads((root/'cc_weights.json').read_text())[name]
        self.name=name;self.factor=factor;self.bias=bias
        self.R=self.default
        self.yc=np.array(Q['ages']);self.sc=np.array(Q['sigmas'])*factor
        self.wc=self.yc/self.sc
        self.nc=len(self.wc)
        self.Rc=sqrt(np.ceil(chi2.ppf(.95,self.nc)*1e9)*1e-9)
        self.Uc=np.c_[self.wc/(self.wc@self.wc),sl.null_space(self.wc[None,:])]
        self.uk=np.array([log1p(z) for z in Q['knots']])
        self.h=np.float64(self.h)
        self.lencc=np.array(Q['height'])
        mids=sorted(set([0.,*self.u,*self.uk]))
        self.blocks=list(zip(mids,mids[1:]))
        self.hab=np.zeros((len(self.blocks),self.nc))
        self.msk=np.zeros((len(self.blocks),self.m))
        self.imp=np.zeros((len(self.blocks),self.m))
        self.active=np.zeros(len(self.blocks))
        for i,(l,r) in enumerate(self.blocks):
            mid=(l+r)/2;k=np.searchsorted(self.uk,mid)
            if 0<k<len(self.uk):self.hab[i,:]=self.lencc[:,k-1]
            for j,w in enumerate(self.u):
                if w>=r:self.msk[i,2*j]=1.
                if w==r:self.imp[i,2*j+1]=exp(-w)
            self.active[i]=int(l>=self.u[0])
        self.ba=Manager(ab)
        self.ba.solve(tol=1.e-5)
        self.start+= [h for a,h in self.ba.best]
        base=History(self.u,[(self.u[-1],self.a)])
        cmin=self.age(base)
        self.sd_max=0.0
        self.fcap=min((abs(self.yc)+bias+(self.Rc+100)*self.sc)/cmin)
        self.scap=self.fcap*integral(self.h,self.u[0])/(self.y[0]-self.R*np.sqrt(self.V[0,0]))
        self.afloor=cmin
        self.anchor=None
    def age(self,f):
        if not hasattr(f,'ages'):f.ages={}
        if self.name not in f.ages:
            out=np.zeros(self.nc)
            for l,r,A,B,g in f.v:
                l0=max(l,self.uk[0]);r0=min(r,self.uk[-1])
                if r0<=l0:continue
                i=np.searchsorted(self.uk,l0,side='right')-1;j=np.searchsorted(self.uk,r0,side='left')
                L=np.maximum(l,self.uk[i:j]);R=np.minimum(r,self.uk[i+1:j+1])
                h=R-L
                val=A*np.exp(g*(L-l)-L)*(np.expm1((g-1)*h)/(g-1) if g!=1 else h)
                out+=self.lencc[:,i:j]@val
            f.ages[self.name]=out
        return f.ages[self.name]
    def price(self,b,c,F0=0.,T=0.):
        M= -self.msk@b;A=self.active*T-self.hab@c;J=-self.imp@b
        seq=[];p=0.
        for i in range(len(self.blocks)-1,-1,-1):
            l,r=self.blocks[i];w=[]
            if M[i]:w.append((0,M[i]))
            if A[i]:w.append((-1,A[i]))
            p,s=step(l,r,w,p+J[i],self.a,self.h)
            seq.extend(s)
        return p+F0,History(self.u,simplify(reversed(seq)))
    def unit(self,F,F0,T):return F0+T*F.weighted(self.u[0],self.u[-1],-1)
    def finite2(self,table,near,S):
        # Variables b[0:m],c[0:k], optional tau for CC norm and k box supports.
        n=self.m;k=self.nc;d=len(table)
        size=n+k+int(not near)+k*int(self.bias>0)
        coeff=np.zeros(size);coeff[n]=1.
        if not near:coeff[n+k]=self.Rc
        if self.bias:coeff[-k:]=self.bias
        nextra=k*2*int(self.bias>0)
        count=d+nextra+n+1+k+1
        mat=np.zeros((count,size));rhs=np.zeros(count)
        T=np.array(table)
        mat[:d,:n+k]=-T[:,:n+k]
        rhs[:d]=-T[:,-1]
        if self.bias:
            mat[d:d+k,-k:]=-np.eye(k)
            mat[d+k:d+2*k,-k:]=-np.eye(k)
            mat[d:d+k,n:n+k]=self.Uc/self.sc[:,None]
            mat[d+k:d+2*k,n:n+k]=-self.Uc/self.sc[:,None]
        i=d+nextra
        cones=[clarabel.NonnegativeConeT(i),clarabel.SecondOrderConeT(n+1),clarabel.SecondOrderConeT(k+1)]
        mat[i,0]=1./self.R
        rhs[i]=-S/self.R
        mat[i+1:i+1+n,:n]=-self.U
        j=i+n+1
        if near:rhs[j]=1.
        else:mat[j,n+k]=-1.
        mat[j+1:,n:n+k]=-self.Uc
        solver=clarabel.DefaultSolver(sp.csc_matrix((size,size)),coeff,sp.csc_matrix(mat),rhs,cones,self.S)
        sol=solver.solve()
        v=np.asarray(sol.x)
        b=self.T.T@(self.U@v[:n]);c=(self.Uc@v[n:n+k])/self.sc
        return b,c,np.maximum(0,np.asarray(sol.z[:d])),sol.z[i]/self.R,str(sol.status)
    def inspect(self,mix,s,F0,T,S):
        Y=sum(f*h.Y for f,h in mix);Z=sum(f*self.age(h) for f,h in mix)
        db=np.linalg.norm(self.T@(Y-s*self.y))
        err=np.maximum(abs(Z-self.yc)-self.bias,0)/self.sc
        dc=np.linalg.norm(err)
        t=sum(f*self.unit(h,F0,T) for f,h in mix)+s*S
        return s*self.R-db,self.Rc-dc,dc,t,Z,Y
    def scale(self):
        z=sum(f*self.age(h) for f,h in self.ba.best)
        u=z/self.sc
        s=u@self.wc/(u@u)
        assert s>0
        return [(f*s,h) for f,h in self.ba.best],s
    def thin(self,mix,F0,T):
        q=np.array([f for f,h in mix])
        A=np.array([np.r_[h.Y,self.age(h),self.unit(h,F0,T)] for f,h in mix]).T
        pos=list(range(len(q)))
        while len(pos)>len(A):
            I=pos[:len(A)+1]
            k=np.linalg.svd(A[:,I],full_matrices=True)[2][-1]
            assert k.min()<0<k.max()
            pick=np.where(k>0)[0]
            h=pick[np.argmin(q[np.array(I)[pick]]/k[pick])]
            q[I]=np.maximum(0,q[I]-k*q[I[h]]/k[h])
            q[I[h]]=0.
            pos.pop(h)
        assert np.linalg.norm(A@(q-np.array([v for v,h in mix])))<1e-8
        return [(q[j],mix[j][1]) for j in pos if q[j]>0]
    def dual_size(self,c):return np.linalg.norm(self.sc*c)
    def cap_margin(self,lim):return self.bias+lim*self.sc
    def compute(self,mode='near',sign=1,tol=1e-6,verbose=False):
        near=mode=='near'
        F0,T,S=(sign*int(mode==k) for k in ['F0','time','scale'])
        if near:anchor,anchor_s=self.scale()
        else:
            anchor,anchor_s=self.anchor
            xi,S0=self.scale()
            delta=self.inspect(xi,S0,F0,T,S)[1]
            margin=self.inspect(anchor,anchor_s,F0,T,S)[1]
            if delta>1.e-4:
                anchor,anchor_s=xi,S0
            else:
                assert margin>1.e-5
                h0=min(.2,margin/(2*max(margin-delta,margin)))
                anchor=[(f*(1-h0),g) for f,g in anchor]+[(f*h0,g) for f,g in xi]
                anchor_s=anchor_s*(1-h0)+S0*h0
        B0,C0,*_=self.inspect(anchor,anchor_s,F0,T,S)
        assert B0>1.e-7 and (near or C0>1.e-7)
        initial=[h for h in self.start]
        if not near:initial+=[h for f,h in anchor]
        def column(f):
            Z=(self.T@f.Y)@self.U
            normal=Z[0]
            return normal,np.r_[Z,(self.age(f)/self.sc)@self.Uc,self.unit(f,F0,T)]/normal
        all=[column(h) for h in initial]
        lower=-1.e99;upper=1.e99;names=set()
        for it in range(400):
            scales,V=zip(*all)
            b,c,coef,s,status=self.finite2(V,near,S)
            names.add(status)
            if s<=0 or min(coef)>10. or max(coef)<1.e-12 or not np.isfinite(b).all():
                if it:break
                raise ValueError((status,mode))
            ev,H=self.price(b,c,F0,T)
            assert abs(ev-self.unit(H,F0,T)+H.Y@b+self.age(H)@c)<1.e-7
            mix=[(x/r,h) for x,r,h in zip(coef,scales,initial) if x>1e-10]
            u,v,d,t,Z,Y=self.inspect(mix,s,F0,T,S)
            shrink=1.
            if u<1.e-9:shrink=min(shrink,(B0-1.e-9)/(B0-u))
            if not near and v<1.e-9:shrink=min(shrink,(C0-1.e-9)/(C0-v))
            if shrink<1.:
                s=s*shrink+anchor_s*(1-shrink)
                mix=[(f*shrink,h) for f,h in mix]+[(f*(1-shrink),h) for f,h in anchor]
                u,v,d,t,Z,Y=self.inspect(mix,s,F0,T,S)
            good=-d if near else t
            vmax=S+self.y@b+self.R*np.linalg.norm(self.C.T@b)
            lim=d if near else self.Rc
            cap=min((self.yc+self.cap_margin(lim))/self.afloor)
            sc0=cap*integral(self.h,self.u[0])/(self.y[0]-self.R*np.sqrt(self.V[0,0]))
            norm=self.dual_size(c)
            bc=c@self.yc+self.bias*np.sum(abs(c))+max(ev,0.)*cap+max(vmax,0.)*sc0
            obj=bc/max(1.,norm) if near else bc+self.Rc*norm
            if good>lower:keep=mix;keeps=s;lower=good
            if obj<upper:upper=obj;cert=(b,c,H,ev,vmax)
            if verbose and (it<3 or it%20==0 or upper-lower<tol):
                print(it,status,len(mix),s,d,good,obj,upper-lower,ev,vmax)
            if upper-lower<tol:break
            initial.append(H);all.append(column(H))
        keep=self.thin(keep,F0,T)
        u,v,d,t,Z,Y=self.inspect(keep,keeps,F0,T,S)
        lower=-d if near else t
        assert u>0 and (near or v>0) and upper-lower>-1.e-7
        if near:self.anchor=keep,keeps
        b,c,H,e,h=cert
        return dict(config=self.name,Rb=self.R,Rc=self.Rc,factor=self.factor,bias=self.bias,slopes=[self.a,self.h],
          mode=mode,sign=sign,iterations=it+1,status=sorted(names),
          s=keeps,dist_b=self.R-u/keeps,dist_c=d,age_predictions=Z.tolist(),bao_predictions=(Y/keeps).tolist(),
          inside=d if near else t,outer=max(0,-upper) if near else upper,gap=upper-lower,
          priceB=b.tolist(),priceC=c.tolist(),control=H.dump(),violation=[e,h],
          mixture=[[f,g.dump()] for f,g in keep])
if __name__=='__main__':
    s=Joint()
    for mode in ['near','scale','F0','time']:
        for sign in ([1] if mode=='near' else [-1,1]):
            c=s.compute(mode,sign,verbose=mode=='scale')
            print(mode,sign,c['inside'],c['gap'],c['iterations'])
