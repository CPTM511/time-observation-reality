"""Initial records for plots and conditional interpolation only."""
from flint import arb,ctx
import json,math
from math import exp,sqrt,log
from pathlib import Path
from scipy.integrate import quad
from beam_focus import move,sample,cert
ctx.prec=132
def exact(v):return float(arb(str(v)))
def get(k):return json.load(open('beam_'+k+'.json'))
def trans(l,a,c,u,v):
    # mean over the window of max_{0<=t<=c} a t - l s t^2
    if v<u:u,v=v,u
    if l==0:return a*c
    t=a/(2*l*c)
    z=min(v,max(u,t))
    first=(z-u)*(a*c-l*(z+u)/2*c*c)
    second=0 if z==v else a*a/(4*l)*log(v/z)
    f=lambda x:a*c-l*x*c*c if x<=t else a*a/(4*l*x)
    val=(first+second)/(v-u)
    check=quad(f,u,v,points=[z],epsabs=1.e-13,epsrel=2.e-12,limit=160)[0]/(v-u)
    assert abs(val-check)<2.e-10*val+1.e-13
    return val
def data():
    t=get('band_cert')['point']
    rows=[(exact(a),exact(c),exact(u),exact(v) if i<5 else 0)for i,(a,c,(u,v))in enumerate(zip(t['a'],t['caps'],t['sides']))]
    J=exact(get('limit_cert')['J'])
    cols=[]
    for j in range(-61,121):
        x=0 if j==-61 else 10.**(j/20)
        terms=[trans(x,*r) for r in rows]
        cols.append([x,sqrt(J*sum(terms)),100*terms[-1]/sum(terms)])
    assert all(cols[i][1]>a[1]for i,a in enumerate(cols[1:]))
    hide=get('hidden');bounds=get('hidden_cert')['bounds']
    assert all(exact(b[2])<r['d']<exact(b[3]) for r,b in zip(hide,bounds))
    focus=get('focus')
    box=[]
    import numpy as np
    for e,_,_,test in focus['probes']:
        q=move(sample(),np.array([-1.,1.,1.,-1.,-1.,1.])*e)
        y=cert(q,.25,[.20481223,.79518777])
        assert (y>0)==(e<.004684532902) and (test>0)==(e>.004684532904)
        box.append([100*e,100*y,100*test])
    values=get('cert')
    profiles=[]
    for k,v in values.items():
        p=[exact(v['single_min'][0]),exact(v['upper']),exact(v['growth_field']),exact(v['radial_field'])]
        assert p==sorted(p)
        profiles.append(p)
    costs=[[0.,exact(values['main']['upper'])]]+[[round(exact(r['m'])*1e6),exact(r['upper'])]for r in get('dust_cert')]
    return dict(slope=[[u/100,math.acosh(sqrt(max(1,(1+u/100)*(1-u/400)))),math.acosh(1+u/100)]for u in range(0,301)],
        box=box,radius=[[v['span'],v['d']*100]for v in hide],profiles=profiles,costs=costs,transition=cols)
if __name__=='__main__':print(json.dumps(data(),indent=2))
