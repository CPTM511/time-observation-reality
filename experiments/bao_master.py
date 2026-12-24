"""Continuous model, ellipsoid in measured coordinates, support-column solver.
Any feasible positive mixture is an inner certificate. Any price vector supplies
an outer certificate after the free initial normalization is bounded.
"""
from bao_support import History,oracle,integral
from bao_data import read
import numpy as np, scipy.sparse as sp, scipy.linalg as sl, clarabel,json
from scipy.stats import chi2
from math import sqrt,log1p,exp
class Manager:
    def __init__(self,ab=(-2,1),source='raw',cut=None,data=None):
        self.z,self.y,self.V=read(source,False,cut) if data is None else data
        self.u=[log1p(t) for t in self.z]
        self.C=sl.cholesky(self.V,lower=True)
        self.T=sl.inv(self.C)
        self.b=self.T@self.y
        self.a,self.h=map(float,ab)
        self.m=len(self.y)
        self.U=np.c_[self.b/(self.b@self.b),sl.null_space(self.b[None,:])]
        self.outer_scale=1/integral(self.a,self.u[0])
        self.S=clarabel.DefaultSettings()
        self.S.verbose=False
        self.S.max_iter=130
        self.S.tol_gap_abs=self.S.tol_gap_rel=self.S.tol_feas=1.e-11
        self.S.tol_infeas_abs=self.S.tol_infeas_rel=1.e-11
        self.S.tol_ktratio=1.e-11
        self.S.equilibrate_enable=True
        self.S.max_threads=1
        self.default=sqrt(np.ceil(chi2.ppf(.95,self.m)*1.e9)*1.e-9)
        self.start=[History(self.u,[(self.u[-1],g)]) for g in np.linspace(self.a,self.h,4)]
        mid=(self.h+self.a)/2
        for i in range(len(self.u)):
            for j in (self.h,self.a):
                self.start.append(History(self.u,[(v,j if k==i else mid) for k,v in enumerate(self.u)]))
        self.best=[]
    def actual(self,price):
        return price
    def history(self,path):
        return History(self.u,path)
    def support(self,terms,price):
        return oracle(terms,price,self.z,self.a,self.h)
    def finite(self,table,R):
        # c white, c=U*x, u_b·c=x0. Conic dual of the restricted mixture.
        n=self.m
        nearest=R is None
        A=np.asarray(table)
        d=len(A)
        cols=n if nearest else n+1
        # The cone height is fixed in the distance problem.
        obj=np.zeros(cols);obj[0]=1.
        L=np.zeros((d+1+n,cols));rhs=np.zeros(len(L))
        L[:d,:n]=-A[:,:n]
        rhs[:d]=-A[:,n]
        L[d+1:,:n]=-self.U
        if nearest:rhs[d]=1.
        else:
            L[d,-1]=-1.
            obj[-1]=R
        cones=[clarabel.NonnegativeConeT(d),clarabel.SecondOrderConeT(n+1)]
        sol=clarabel.DefaultSolver(sp.csc_matrix((cols,cols)),obj,sp.csc_matrix(L),rhs,cones,self.S).solve()
        c=self.T.T@(self.U@np.asarray(sol.x[:n]))
        w=np.maximum(0,np.asarray(sol.z[:d]))
        return c,w,str(sol.status)
    def column(self,h,terms):
        price=(self.T@h.Y)@self.U
        scale=price[0]
        assert scale>0
        return np.r_[price,h.cost(terms)]/scale,scale
    def mixture(self,seq):
        return [(v,self.history([(self.u[-1] if t is None else t,g) for t,g in s])) for v,s in seq]
    def obs(self,mix,terms):
        v=np.array([a for a,b in mix])
        Y=v@np.array([b.Y for a,b in mix])
        return Y,np.linalg.norm(self.T@(Y-self.y)),v@np.array([b.cost(terms) for a,b in mix])
    def compact(self,mix,terms):
        # Eliminate redundant columns while retaining measured coordinates and reward.
        if len(mix)<=self.m+1:return mix
        q=np.array([f for f,h in mix])
        A=np.array([np.r_[h.Y,h.cost(terms)] for f,h in mix]).T
        pos=list(range(len(q)))
        while len(pos)>self.m+1:
            I=pos[:self.m+2]
            k=np.linalg.svd(A[:,I],full_matrices=True)[2][-1]
            assert k.min()<0<k.max()
            pick=np.where(k>0)[0]
            h=pick[np.argmin(q[np.array(I)[pick]]/k[pick])]
            q[I]=np.maximum(0,q[I]-k*q[I[h]]/k[h])
            q[I[h]]=0.
            pos.pop(h)
        out=[(q[j],mix[j][1]) for j in pos if q[j]>0]
        assert np.linalg.norm(A@(q-np.array([v for v,h in mix])))<1.e-8
        return out
    def solve(self,terms=None,R='default',tol=2.e-7,anchor=None,verb=False,limit=360):
        nearest=terms is None
        if nearest:R=None;terms=[]
        elif R=='default':R=self.default
        weights=[];cols=[];table=[]
        def add(h):
            cols.append(h)
            m,scale=self.column(h,terms)
            weights.append(scale);table.append(m)
        if anchor is None:anchor=self.best
        for h in self.start:add(h)
        if not nearest:
            assert anchor
            Ya,r0,tau0=self.obs(anchor,terms)
            if r0>=R:raise ValueError(('no interior input',r0,R))
            for f,h in anchor:add(h)
        best_in=float('-inf');best_out=float('inf')
        statuses=set()
        itbest=0
        for it in range(limit):
            price,coef,status=self.finite(table,R)
            statuses.add(status)
            if not np.isfinite(price).all() or not np.isfinite(coef).all() or max(coef)==0:
                if itbest>0:break
                raise ValueError((status,it,price,coef))
            violation,col=self.support(terms,price)
            h=self.history(col)
            assert abs(h.cost(terms)-h.Y@self.actual(price)-violation)<1e-7
            norm=np.linalg.norm(self.C.T@price)
            # A sparse feasible mixture, adjusted toward the interior when needed.
            merged=[(v/w,K) for v,w,K in zip(coef,weights,cols) if v>1e-9]
            if not merged:raise ValueError(status)
            Y,d,v=self.obs(merged,terms)
            if not nearest and d>R-1e-9:
                shrink=(R-1e-9-r0)/(d-r0)
                merged=[(f*shrink,g) for f,g in merged]+[(f*(1-shrink),g) for f,g in anchor]
                Y,d,v=self.obs(merged,terms)
            val=-d if nearest else v
            lim=(self.y[0]+(d if nearest else R)*np.sqrt(self.V[0,0]))*self.outer_scale
            obj=(price@self.y+max(violation,0)*lim)/(max(1.,norm) if nearest else 1.)+(0. if nearest else R*norm)
            if val>best_in:
                best_in=val;keep=merged;itbest=it
            if obj<best_out:
                best_out=obj;cert=price.copy();viobest=violation
            gap=best_out-best_in
            if verb and (it<4 or it%15==0 or gap<tol):
                print(it,status,len(merged),round(d,7),round(val,9),round(obj,9),gap,violation)
            if gap<tol:break
            if it>=limit-1:break
            add(h)
        keep=self.compact(keep,terms)
        if nearest:self.best=keep
        Y,d,v=self.obs(keep,terms)
        best_in=-d if nearest else v
        assert nearest or d<R
        out=dict(kind='closest' if nearest else 'support',slopes=[self.a,self.h],radius=R,terms=terms,
             inner=-best_in if nearest else best_in,outer=max(0,-best_out) if nearest else best_out,gap=best_out-best_in,
             price=cert.tolist(),violation=viobest,observed=Y.tolist(),dist=d,
             control=self.history(self.support(terms,cert)[1]).dump(),
             iterations=it+1,best_index=itbest,status=sorted(statuses),mixture=[[f,h.dump()] for f,h in keep])
        assert gap>=-1.e-6
        return out
def run():
    for ab in [(-2,1),(-.5,1),(-4,2),(-2,0)]:
        s=Manager(ab)
        r=s.solve(verb=True);print(ab,r['inner'],r['gap'],r['dist']**2)
        if r['dist']>=s.default:continue
        for sign in [1,-1]:
            x=s.solve([(.51,2.33,-1,sign)],verb=False)
            print(sign,x['inner'],x['gap'],x['dist']**2,x['iterations'],x['status'])
if __name__=='__main__':run()
