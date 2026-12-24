"""Find rational candidate pairs on a finite grid for the unrestricted survival-clock lower bound.
This optimizer does not certify the final bound. See dust_certificate.py.
"""
import numpy as np, json
from scipy.optimize import linprog
from scipy.special import expit

def solve(n,p,guard=0):
    # limit extreme x when solver rows are tiny
    X=np.unique(np.r_[np.linspace(.005,.99995,1050),expit(np.linspace(-4,11,250))])
    H=X[:,None]**np.arange(1,n+1)[None,:]
    D=np.column_stack([H,-H]); B=p*X**(2*n)
    norm=np.sqrt(X*(1-X))
    C=np.vstack([np.r_[np.ones(n),np.zeros(n+1)],np.r_[np.zeros(n),np.ones(n),0]])
    best=None
    for _ in range(18):
        w=np.maximum(1.e-5,norm)
        A=np.vstack([np.column_stack([D/w[:,None],-np.ones_like(X)]),np.column_stack([-D/w[:,None],-np.ones_like(X)])])
        b=np.r_[B/w,-B/w]
        res=linprog(np.r_[np.zeros(2*n),1],A,b,C,[1,1-p],bounds=[(guard,1) if i==0 or i==n else (0,None)for i in range(2*n+1)],method='highs',
                  options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
        if not res.success:break
        a=res.x[:n];c=res.x[n:-1]
        q=H@a;r=H@c+B
        new=np.sqrt(np.maximum(1.e-25,q*(1-q)))
        actual=np.max((r-q)**2/(new**2))
        if best is None or actual<best[0]:
            best=(actual,a,c)
        norm=.6*new+.4*norm
    out={'n':n,'p':p,'bound_guess':best[0]}
    for key,row,y in zip(['short','long'],best[1:],[1,1-p]):
        val=np.maximum(np.round(row*10**12).astype(np.int64),0)
        val[np.argmax(val)]+=int(round(y*10**12))-sum(val)
        out[key]={j+1:int(v)for j,v in enumerate(val)if v>0}
    return out
if __name__=='__main__':
    print(json.dumps([solve(20,p,.02)for p in [.1,.01,.001]]))
