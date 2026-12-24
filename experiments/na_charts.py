"""Downstream display tables. Recompute every plotted count prediction."""
import json
from na_fit import *
def read(k):return json.load(open('na_'+k+'.json'))
fit_data=read('fit')
ident=read('ident')
def plots():
    out={}
    tag=fit_data['script']['fits']['primary']
    scans=[]
    for key,opts in [('script',{}),('text',BRANCH)]:
        q=fit_data[key]['fits']['primary']
        m=models(**opts)
        actual=[]
        for i,j in enumerate(even):
            d=dict(scan=int(j+1),g2=powers[j,1],count=n[j],x=x[j],obs=y[j],wave=100*(y[j]*41/n[j]-1))
            for model in ('quantum','classical'):
                V=m[model][j]
                z=q[model]
                phi=z['phase'];g=z['scale']
                u=1+V*g*np.cos(angles[j]+phi)
                d[model]=[V*g,phi,u.mean()]
                assert abs(np.sum(y[j]*np.log(u/u.mean()))-z['rows'][i])<1.e-7
                assert 100*max(abs((1+V*g)/u.mean()-1),abs((1-V*g)/u.mean()-1))<20
            d['gap']=q['vs_classical']['rows'][i]
            actual.append(d)
        scans.append(actual)
    out['scans']=scans
    rows=ident['continuous']['values']
    out['gap']=[[r[k]for k in ('tau','fixed_kl','kl','ll','scale')]for r in rows]
    ref=ident['primary']['values'][6]
    out['gap'].append([ref[k] for k in ('tau','fixed_kl','kl','ll','scale')])
    out['gap'].sort()
    out['init']=next(i for i,u in enumerate(out['gap']) if u[0]==2.84)
    scale=read('scale')
    out['scale']=[scale['grid'],scale['W']]
    p=read('moments')['scale']
    out['ratio']=[p['grid'],p['C']]
    assert min(out['ratio'][1])>0.
    print(json.dumps(out,ensure_ascii=False,default=serial,allow_nan=False,separators=(',',':')))
if __name__=='__main__':plots()
