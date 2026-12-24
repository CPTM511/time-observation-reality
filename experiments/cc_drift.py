"""Minimum age trend needed to reproduce two central slopes.
Shared arbitrary function of redshift vs separate nuisance functions. No age noise in this diagnostic.
"""
from cc_joint import Joint,root
import numpy as np
import scipy.sparse as sp
import clarabel,json,sys
class Drift(Joint):
    def __init__(self,name,common):
        super().__init__(name)
        assert self.nc==2
        self.common=common
        Q=json.loads((root/'cc_weights.json').read_text())[name]
        B=np.array(Q['height'])*np.diff(Q['knots'])[None,:]
        if not common:B=np.eye(2)
        self.B=B[:,B.sum(axis=0)>0]
        self.sum=self.B.sum(axis=1)
        # Polar norm and dual unit ball support. One pair of opposite normal rays per generator.
        G=np.c_[self.B[1,:],-self.B[0,:]]
        t=np.sum(abs(G@self.B),axis=1)
        assert min(t)>0
        self.G=G/t[:,None]
        order=np.argsort(np.arctan2(self.B[1],self.B[0]))
        step=np.cumsum(self.B[:,order],axis=1)
        half=(2*step-self.sum[:,None]).T
        self.corners=np.vstack([half,-half])
        assert np.max(abs(self.G@self.corners.T))<1+1.e-11
    def dual_size(self,c):return np.sum(abs(c@self.B))
    def cap_margin(self,lim):return lim*self.sum
    def inspect(self,mix,s,F0,T,S):
        u,_,_,t,Z,Y=super().inspect(mix,s,F0,T,S)
        g=np.max(abs(self.G@(Z-self.yc)))
        return u,1-g,g,t,Z,Y
    def finite2(self,table,near,S):
        assert near and S==0.
        n=self.m;k=self.nc;d=len(table);j=d+len(self.corners);size=n+k
        obj=np.zeros(size);obj[n]=1.
        A=np.zeros((j+n+1,size));r=np.zeros(len(A))
        M=np.array(table)
        A[:d]=-M[:,:size]
        A[d:j,n:]=self.corners@(self.Uc/self.sc[:,None])
        r[d:j]=1.
        A[j,0]=1./self.R
        A[j+1:,:n]=-self.U
        cones=[clarabel.NonnegativeConeT(j),clarabel.SecondOrderConeT(n+1)]
        sol=clarabel.DefaultSolver(sp.csc_matrix((size,size)),obj,sp.csc_matrix(A),r,cones,self.S).solve()
        v=np.asarray(sol.x)
        return self.T.T@(self.U@v[:n]),self.Uc@v[n:]/self.sc,np.maximum(0,sol.z[:d]),sol.z[j]/self.R,str(sol.status)
    def issue(self):
        z=self.compute(tol=1.e-6)
        z['common']=bool(self.common)
        for k in ('Rc','factor','bias','sign'):z.pop(k)
        z['mode']='minimum_drift'
        # Exact monotone H comparison by positive initial segments.
        Q=json.loads((root/'cc_weights.json').read_text())[self.name]
        H=np.array(Q['height'])
        w=np.diff(np.log1p(Q['knots']))
        v=H@w
        h,m=(H*w).cumsum(axis=1)
        assert np.all(m[h==0]==0)
        ratio=max(m[h>0]/h[h>0])
        i=np.flatnonzero(h>0)[np.argmax(m[h>0]/h[h>0])]
        v=np.array([h[i],m[i]])
        assert abs(ratio-v[1]/v[0])<1.e-10
        direction=np.array([-ratio,1.])
        width=self.dual_size(direction)
        drift=direction@self.yc/width
        actual=self.yc-drift*(self.B@np.sign(direction@self.B))
        assert drift>0 and min(actual)>0 and abs(direction@actual)<1.e-11
        z.update(nec=dict(k=ratio,norm=width,delta=drift,Hinv=actual[0]/v[0],cutoff=Q['knots'][i+1]),overlap=float(np.minimum(H[0],H[1])@np.diff(Q['knots'])))
        return z
def main():
    out={}
    for n in ['two','riess','johansson','thomas','sn100']:
        for v in [0,1]:
            D=Drift(n,v)
            z=D.issue();out[n+'_'+str(v)]=z
            print(n,v,z['nec']['delta'],z['inside'],z['gap'],file=sys.stderr,flush=True)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
