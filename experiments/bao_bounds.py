"""Primary projection and predefined comparators. See plan_bao.md.
The certificates are serialized alongside the summaries for independent checks.
"""
from bao_master import Manager
import json,sys
def row(s):
    return dict(slopes=[s.a,s.h],R=s.default,z=s.z.tolist(),mean=s.y.tolist(),cov=s.V.tolist())
def pair(s,lo,hi,j=-1,R='default',tol=3e-7):
    return [s.solve([(float(lo),float(hi),int(j),sign)],R,tol) for sign in [-1,1]]
def compact(pair):
    return [-pair[0]['inner'],pair[1]['inner'],max(e['gap'] for e in pair)]
def group(a,b,**kw):
    s=Manager((a,b),**kw);z=s.z
    res=row(s)
    closest=s.solve(tol=5.e-8)
    res['nearest']=closest
    res['span']=pair(s,z[0],z[-1])
    res['full']=pair(s,0,z[-1])
    if closest['inner']<1:
        res['one']=pair(s,z[0],z[-1],R=1.,tol=5.e-7)
    for k,(l,h) in enumerate(zip([0,*z],z)):
        res['piece_%d'%k]=pair(s,l,h)
    return res
cases={'dec':(-2,1,{}),'slow':(-.5,1,{}),'wide':(-4,2,{}),'nonacc':(-2,0,{}),
        'rounded':(-2,1,dict(source='rounded')),'lowz':(-2,1,dict(cut=5))}
def summary(R):
    return {n:dict(nearest=[b['nearest']['inner'],b['nearest']['gap']],
                  **{k:compact(p) for k,p in b.items() if isinstance(p,list) and len(p)==2 and isinstance(p[0],dict)}) for n,b in R.items()}
def main():
    results={}
    for n,(a,b,o) in cases.items():
        results[n]=group(a,b,**o)
        print(n,summary({n:results[n]})[n],file=sys.stderr,flush=True)
    with open('bao_bounds_cert.json','w') as o:json.dump(results,o,separators=(',',':'))
    print(json.dumps(summary(results),indent=2))
if __name__=='__main__':main()
