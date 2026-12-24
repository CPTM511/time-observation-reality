"""Finite non-adaptive lifetime schedules; optimization guesses only.
A separate analytic certificate checks the full time range for rounded answers.
"""
import numpy as np,json
from scipy.optimize import linprog

def q(t,r):
    x=np.outer(t,r)
    return -np.expm1(-x)/np.maximum(1.e-300,x)+(x==0)
def solve(p,rate_max=600):
    r=np.geomspace(.1,rate_max,86)
    t=np.r_[np.linspace(0,1,1601),np.linspace(1.0005,2,300),np.linspace(2,2.5,250),
            np.geomspace(1.e-6,.2,500)]
    row=q(t,r)
    # objective gap h1 - h0. unknown coeff+, coeff-, high threshold, global floor, low threshold
    l=len(r)
    def bounds(s,a,b,c):
        return np.column_stack([s,-s,np.broadcast_to([a,b,c],(len(s),3))])
    A=np.vstack([bounds(row[t<=1],-1,0,0),bounds(-row,0,1,0),bounds(-row[t>=2],0,0,1),np.r_[np.ones(2*l),np.zeros(3)]])
    result=linprog(np.r_[np.zeros(2*l),1,p-1,-p],A,np.r_[np.zeros(len(A)-1),1],bounds=[(0,None)]*(2*l)+[(None,None)]*3,
        method='highs',options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
    if not result.success:raise RuntimeError(result.message)
    c=result.x[:l]-result.x[l:2*l];keep=np.where(abs(c)>1.e-8)[0]
    return dict(p=p,limit=rate_max,guesses=result.x[-3:].tolist(),gap=-result.fun,
                schedule=[[int(round(r[k]*1.e12)),int(round(c[k]*1.e12))] for k in keep])
if __name__=='__main__':
    print(json.dumps([solve(p)for p in [.1,.01,.001]]))
