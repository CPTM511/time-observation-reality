"""Independent numerical optimization and supplement cross-check.
Primary processed measurements Zheng et al., Nat. Commun. 14 (2023), DOI
10.1038/s41467-023-40629-8, Fig 3/4, plus arXiv:2207.07145 supplementary table 1.
Additional analyses are exploratory and use no assumption of independent edges.
"""
import itertools,json,re,csv
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from math import sqrt
R=Path(__file__).absolute().parent
def read(x):
    with (R/x).open(newline='') as f:return list(csv.reader(f))
def ratio(s):return float(F(s))
class Network:
    def __init__(self,a):
        self.data=a
        u=np.eye(5)[:,:4]
        self.delta={k:u[int(k[0])-1]-u[int(k[1])-1] for k in a}
        W=np.stack([self.delta[k] for k in a.keys()])
        y=np.array(list(a.values()),dtype=float)
        self.D=np.vstack([W,-W]);self.b=np.r_[y[:,0],-y[:,0]]
        self.s=np.r_[y[:,1],y[:,1]]
    def find(self,order='',eq=False,known=None,common=False,objective=None,q=None):
        A=self.D.copy()
        h=self.b.copy()
        s=np.ones_like(h) if common else self.s
        if order:
            u=np.eye(5)[:,:4]
            perm=[int(j)-1 for j in order]
            gaps=np.diff(u[perm],axis=0)
            A=np.vstack([A,gaps]);h=np.r_[h,np.zeros(len(gaps))]
            s=np.r_[s,np.zeros(len(gaps))]
        if eq:
            A=A@np.arange(4.,0.,-1)[:,None]
            bds=[(known,known) if known is not None else (0,None)]
        else:bds=[(None,None)]*4
        if q is None:
            A=np.c_[A,-s];goal=np.r_[np.zeros(len(bds)),1.]
            bds+=[(0,None)]
        else:goal=objective;h+=q*s
        r=linprog(goal,A_ub=A,b_ub=h,bounds=bds,method='highs')
        if not r.success:raise ValueError(r.message)
        return float(r.fun),list(map(float,r.x))
    def ranks(self):
        a={}
        for perm in itertools.permutations('12345'):
            k=''.join(perm);a[k]=self.find(order=k)[0]
        return dict(closest_order=sorted(a,key=a.get)[:8],
              thresholds={k:a[k] for k in sorted(a,key=a.get)},
              count_closed_q1=sum(u<=1+1e-9 for u in a.values()),
              count_closed_q2=sum(u<=2+1e-9 for u in a.values()),
              count_strict_q2=sum(u<2-1e-9 for u in a.values()))
def check_fig3(base):
    a=read('qclock3.csv')[2:]
    y,z=np.array([x[4:6] for x in a],float).T
    mu=float(np.linalg.lstsq((1/z)[:,None],y/z,rcond=None)[0][0]);q=sum(((y-mu)/z)**2)
    assert abs(mu-base['gradient']['weighted'])<1e-13
    assert abs(q-base['gradient']['chisq'])<1e-12
    yse=np.sqrt(q/13/sum(1/z**2))
    x,y,z=np.array([r[:3] for r in a[:4]],float).T
    for style,tb in base['distance'].items():
        w=1/z if style=='inverse_variance' else np.ones(4)
        for model,t in tb.items():
            if model in ('GR','zero'):B=[0,(-10.9 if model=='GR' else 0),0]
            else:
                cols=dict(same_sign_amplitude=[0],slope=[1],intercept=[0,1],quadratic=[1,2])[model]
                X=np.array([x**j for j in cols]).T
                for j in range(5):
                    ok=np.arange(4)!=j
                    b=np.linalg.lstsq(X[ok]*w[ok,None],(w*y)[ok],rcond=None)[0]
                    if j==4:
                        B=np.zeros(3);B[cols]=b
                    else:assert abs(X[j]@b-t['pred'][j])<1e-12
            assert max(abs(np.array(B)-t['coefs']))<1e-12
    low=abs(mu)/sqrt(2.55**2+yse**2)
    high=abs(mu)/sqrt(2.45**2+yse**2)
    return dict(gradient=mu,inflated_sem=yse,z0_implied_if_sys_rounds_to_2p5=[low,high],
         z0_max_if_total_rounds_to_2p6=abs(mu)/2.55,consistent_with_4p9_by_ordinary_rounding=bool(high>=4.85))
def main():
    base=json.loads((R/'redshift.json').read_text())
    shape=base['heights']
    tab=read('qclock4.csv')
    data={''.join(re.findall(r'\d',tab[0][j])):[F(x)*10 for x in tab[2][j:j+2]] for j in range(0,20,2)}
    assert len(data)==10
    n=Network(data)
    for ax,key in [(n.find()[0],'min_factor'),(n.find(common=True)[0],'min_absolute_mm')]:
        assert abs(ax-ratio(shape[key]))<1.e-12
    for k in ('known_step','unknown_step'):
        q,z=n.find(eq=True,known=2.5 if k=='known_step' else None)
        assert abs(q-ratio(shape[k]['q']))<1e-10 and abs(z[0]-ratio(shape[k]['mm']))<1.e-10
    for j,z in shape['tie_or_reverse'].items():
        q=n.find(order=j[::-1])[0]
        assert abs(q-ratio(z['q']))<1.e-10
    for q,t in shape['q_bounds'].items():
        for e,(l,h) in t['range_mm'].items():
            for sign,val in [(1,l),(-1,h)]:
                z=n.find(q=ratio(q),objective=n.delta[e]*sign)[0]
                assert abs(sign*z-ratio(val))<1.e-9
    # gravitational acceleration magnitude held at 9.803 m/s^2 as in supplement
    # z in units of 10^-19 per mm
    scale=F('9.803')*10**16/299792458**2
    ref={};check={}
    for i,j,y,s,h,k,x,l in read('redshift_sup.csv')[1:]:
        key=i+j
        assert data[key]==[F(h)*10,F(k)*10]
        assert F(x)*10==F(5,2)*(int(j)-int(i))
        a,b=-F(y)/scale,F(s)/scale
        ref[key]=[a,b]
        check[key]=[float(t-u) for t,u in zip([a,b],data[key])]
        # Accommodate the two separate printing precisions, not a claim about hidden data
        assert max(abs(z) for z in check[key])<=.05+.005/scale
    f=Network(ref)
    x,y=ref['34'];err=F(5,1000)/scale
    out=dict(kind='secondary audit + exploratory resolution analysis',fig3=check_fig3(base),
        fig4=dict(all_60_interval_endpoints_LP_passed=True,order_space=n.ranks()),
        supplement=dict(geopotential_scale_1e19_mm=float(scale),height_minus_fig4_mm=check,
        qmin=f.find()[0],min_common_mm=f.find(common=True)[0],
        minimum_equal_spacing=f.find(eq=True),q_at_nominal=f.find(eq=True,known=2.5)[0],
        point_q34=float(x/y),independent_rounding_bracket_q34=[float((x-err)/(y+err)),float((x+err)/(y-err))],
        lower_margin34_raw_mm=[float(x-y-2*err),float(x-y+2*err)],order_space=f.ranks()))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
