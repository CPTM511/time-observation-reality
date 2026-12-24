"""Joint T, L1 support for one photon redshift. Halfplanes and internal points."""
from bao_bounds import row
from bao_master import Manager
import numpy as np,json
def main():
    s=Manager();s.solve()
    R=row(s);v=[]
    for i in range(48):
        t=i*np.pi/24.
        a,b=np.cos(t),np.sin(t)/2
        if i%12==0:
            a=float(round(a));b=round(2*b)/2
        u=(0.,.903,-1,a)
        w=(0.,.903,1,b)
        r=s.solve([u,w],tol=7.e-7)
        R[str(i)]=r
        c=s.mixture(r['mixture'])
        x=s.obs(c,[(0.,.903,-1,1.)])[2];y=s.obs(c,[(0.,.903,1,1.)])[2]
        assert abs(a*x+b*y-r['inner'])<1.e-10
        v.append([float(a),float(b),float(x),float(y),r['inner'],r['outer']])
    with open('bao_bands_cert.json','w') as f:json.dump({'dec':R},f,separators=(',',':'))
    print(json.dumps(v))
if __name__=='__main__':main()
