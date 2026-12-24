"""Independent multiplicative shifts (one per noiseless BAO component).
The published additive covariance is held fixed. This is a sensitivity model.
"""
from bao_master import Manager
from bao_bounds import row
import numpy as np,scipy.sparse as sp,clarabel,json,sys
def project(y,Y,V,delta):
    # Mahalanobis projection onto a box around latent Y, exploiting independent pairs.
    Z=np.zeros_like(Y)
    for i in range(0,len(y),2):
        sl=slice(i,i+2)
        v=V[sl,sl];w=y[sl]
        lo,hi=Y[sl]*(1-delta),Y[sl]*(1+delta)
        if min(w-lo)>=0 and min(hi-w)>=0:
            Z[sl]=w;continue
        res=[]
        for u in (lo,hi):
            for k in range(2):
                z=np.array(u);q=1-k
                z[q]=np.clip(w[q]+v[q,k]/v[k,k]*(u[k]-w[k]),lo[q],hi[q])
                r=z-w
                res.append((r@np.linalg.solve(v,r),z))
        Z[sl]=min(res,key=lambda e:e[0])[1]
    return Z
class Shifted(Manager):
    def __init__(self,delta):
        super().__init__()
        self.delta=delta
        self.B=self.T.T@self.U
        self.SD=np.diag(self.C@self.C.T)**.5
        self.balance=self.SD[:,None]*self.B
        self.outer_scale/=1-delta
    def column(self,h,terms):
        v,w=super().column(h,terms)
        return np.r_[v,h.Y/self.SD/w],w
    def finite(self,table,R):
        n=self.m;d=len(table);m=2*n+int(R is not None)
        V=np.asarray(table)
        dest=np.zeros(m);dest[0]=1
        A=np.zeros((d+3*n+1,m));r=np.zeros(len(A))
        A[:d,:n]=-V[:,:n];A[:d,n:2*n]=self.delta*V[:,n+1:]
        r[:d]=-V[:,n]
        A[d:d+n,:n]=self.balance
        A[d+n:d+2*n,:n]=-self.balance
        A[d:d+n,n:2*n]=A[d+n:d+2*n,n:2*n]=-np.eye(n)
        A[-n:,:n]=-self.U
        if R is None:r[-n-1]=1.
        else:dest[-1]=R;A[-n-1,-1]=-1
        cones=[clarabel.NonnegativeConeT(d+2*n),clarabel.SecondOrderConeT(n+1)]
        sol=clarabel.DefaultSolver(sp.csc_matrix((m,m)),dest,sp.csc_matrix(A),r,cones,self.S).solve()
        p=self.B@np.array(sol.x[:n])
        return p,np.maximum(0,sol.z[:d]),str(sol.status)
    def obs(self,mix,terms):
        Y,_,v=super().obs(mix,terms)
        Z=project(self.y,Y,self.V,self.delta*(1-1.e-10))
        return Y,np.linalg.norm(self.T@(Z-self.y)),v
    def support(self,terms,price):
        return super().support(terms,price-self.delta*abs(price))
    def actual(self,price):return price-self.delta*abs(price)
    def issue(self,result):
        Y=np.array(result['observed'])
        Z=project(self.y,Y,self.V,self.delta*(1-1.e-10))
        result.update(bias=self.delta,factor=(Z/Y).tolist())
        return result
def main():
    out={};short={}
    for a in [.005,.01,.02]:
        s=Shifted(a)
        q=row(s);q['nearest']=s.issue(s.solve(tol=2e-6))
        for name,lo in [('span',.51),('full',0.)]:
            q[name]=[s.issue(s.solve([(lo,2.33,-1,g)],tol=2e-6)) for g in [-1,1]]
        short[str(a)]=dict(nearest=q['nearest']['inner'],span=[t['inner'] for t in q['span']],full=[t['inner'] for t in q['full']])
        out[str(a)]=q
        print(a,short[str(a)],file=sys.stderr,flush=True)
    with open('bao_bias_cert.json','w') as f:json.dump(out,f,separators=(',',':'))
    print(json.dumps(short,indent=2))
if __name__=='__main__':main()
