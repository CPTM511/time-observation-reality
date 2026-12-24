"""Presentation samples only; formal results use the non-gridded certificates."""
import numpy as np,json
from math import log1p,expm1,exp
from numpy.polynomial.legendre import leggauss
from pathlib import Path
from flint import arb
root=Path(__file__).resolve().parent
def read(f):return json.loads((root/f).read_text())
def fluid():
    x,w=leggauss(20)
    S=28.5
    z=[0,.51,.706,.934,1.321,1.484,2.33];b=read('bao_fluid_proof.json')['1']
    def step(l,r,t):
        start=t['start']
        sw=[l]+[l+float(arb(i))*(r-l) for i in t['center']]+[r]
        p=1-.21+.21*exp(3.24*l);v=.21*3.24*exp(3.24*l);cum=0
        u=np.linspace(l,r,201);F=np.zeros_like(u)
        for j,(s,h) in enumerate(zip(sw,sw[1:])):
            rate=start if j%2==0 else 9-start
            mask=(u>=s)&(u<=h)
            def mass(d):
                y=s+(d[:,None]-s)*(1+x)/2
                P=p+v*np.expm1(rate*(y-s))/rate
                return S*((np.exp(y)/np.sqrt(P))@w)*(d-s)/2
            F[mask]=cum+mass(u[mask])
            cum+=mass(np.array([h]))[0]
            p+=v*expm1(rate*(h-s))/rate
            v*=exp(rate*(h-s))
        assert abs(F[-1]-float(arb(t['moments'][1])))<2.e-13
        assert abs(F[100]-float(arb(t['moments'][-1])))<2.e-13
        return F
    extent=0;seq=[]
    for c,left,right in zip(b['cells'],z,z[1:]):
        l,r=log1p(left),log1p(right)
        old,new=[step(l,r,t) for t in c]
        d=old-new
        assert abs(d[-1])<1.e-13 and np.min(d[1:-1])>0
        d[-1]=0
        peak=b['optimum'][len(seq)]
        seq.append(dict(lo=left,hi=right,opt=float(arb(peak['z'])),gap=float(arb(peak['max_gap'])),d=np.round(d*1000,10).tolist(),M=np.round(old+extent,12).tolist(),
            limit=float(max(d*1000))*1.09))
        extent+=old[-1]
    return seq
def main():
    a=read('bao_bounds.json')
    b=read('bao_bands.json')
    q=read('cc_weights.json')['two']
    t=read('bao_flat.json')['span']['L-1']
    labels=['Continuity only','Broad slope limits','Dominant energy condition','Nonpositive pressure added','No acceleration','Matter and vacuum']
    intervals=[read('bao_light.json')['unbounded']['span']['ellipsoid']['L-1']]+[a[n]['span'][:2] for n in ['wide','dec','slow','nonacc']]+[[v[0] for v in t]]
    print(json.dumps(dict(fluid=fluid(),bands=b,ages=[q['knots'],*q['height']],labels=labels,intervals=intervals),ensure_ascii=False,separators=(',',':')))
if __name__=='__main__':main()
