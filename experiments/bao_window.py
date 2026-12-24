"""Hypothetical redshift-uniform averaging. Same summaries and covariance.
This is a sensitivity model, not the DESI response. See also bao_window_proof.
"""
import numpy as np,json,sys
from math import log1p,fsum
from bao_master import Manager
from bao_support import History,oracle,integral
from bao_bounds import row,compact,pair
class Survey(Manager):
    def __init__(self,w,mode='uniform',ab=(-2,1)):
        super().__init__(ab)
        self.mode=mode
        self.w=w
        self.bands=[(z-w*(1+z),z+w*(1+z)) for z in self.z]
        self.xmax=self.bands[-1][1]
        self.u=[*self.u[:-1],log1p(self.xmax)]
        self.outer_scale=1/integral(self.a,log1p(self.bands[0][0]))
        self.measures=[]
        for l,r in self.bands:
            self.measures.extend([[(0.,l,0,1.),(l,r,0,(1+r)/(r-l)),(l,r,1,-1/(r-l))],
                            [(l,r,0,1/(r-l))]])
        self.start=[self.history([*p.seq[:-1],(self.u[-1],p.seq[-1][1])]) for p in self.start]
    def history(self,path):
        h=History(self.u,path)
        h.Y=np.array([h.cost(t) for t in self.measures])
        return h
    def support(self,terms,price):
        q=terms+[(l,r,n,-k*d) for k,w in zip(price,self.measures) for l,r,n,d in w]
        return oracle(q,[0.,0.],[self.xmax],self.a,self.h)
def main():
    cases=[];out=[]
    for w in [.005,.01,.03,.05,.10]:
        s=Survey(w)
        A=row(s)
        A.update(half=w,nearest=s.solve(tol=4.e-7))
        a=A['nearest']
        ret=dict(half=w,nearest=a['inner'],gap=a['gap'])
        if a['inner']<s.default:
            A['span']=pair(s,.51,2.33,tol=2.e-6)
            A['full']=pair(s,0.,2.33,tol=2.e-6)
            ret.update(span=compact(A['span']),full=compact(A['full']))
        print(ret,file=sys.stderr,flush=True)
        out.append(ret);cases.append(A)
    with open('bao_window_cert.json','w') as f:json.dump(cases,f,separators=(',',':'))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
