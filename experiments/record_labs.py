"""Public *summary data* and a prospective common clock-law sensitivity exercise.
T27 Table I; T29 abstract; T83 pp. 275-276. Uncertainties are not independent
intervals. Simultaneous k-sigma rectangles are sensitivity analyses only.
Python standard library, decimal 60 digits.
"""
from decimal import Decimal as D,getcontext
from itertools import product
import json
getcontext().prec=60
def rss(x):return sum(i*i for i in x).sqrt()
def state(vec):
    a,p,r,s=vec
    v=p/r;u=a/s
    beta=(v-u)/(v+u)
    gamma=1/(1-beta**2).sqrt()
    k=2*v*u/(v+u)
    q=(u*v).sqrt()
    assert abs(k*gamma-q)<D('1e-55')
    return (q,beta,gamma,k)
def limits(g1,R1,g2):
    mult=(g2**2-1)/(g1**2-1)
    assert R1>=1 and R1<=g1 and g2>g1
    # sharp mean spectral deficit and high-speed excess bounds from one speed
    return dict(mean_low=(R1**2-1)/(g1**2-1),mean_high=(R1-1)/(g1-1),
                high_speed_low=(g2-1)/(g1-1)*(R1-1),
                high_speed_high=(1+mult*(R1**2-1)).sqrt()-1,
                odd_lower=(g1-1)/(R1-1) if R1>1 else None)
def main():
    office=['384225534.98','777210326.98','546455143.0','546474960.7']
    errors=['1.6','1.25','.43','.43']
    u=list(map(D,office));du=list(map(D,errors))
    R,v,g,F=state(u)
    weights=[R*b/a/2 for a,b in zip(u,du)]
    sigma=rss(weights)
    g2,dg2,t,dt=map(D,['29.327','.004','2.19711','.00008'])
    li=dict(source='T27 v1 Table I MHz [a,p,rest1,rest2]',central=office,sigma_values=errors,
            R=R,beta=v,gamma=g,F=F,ppb=(R-1)*10**9,rss_ppb=sigma*10**9,
            rss_corr_min_ppb=(2*max(weights)-sum(weights))*10**9,
            rss_corr_max_ppb=sum(weights)*10**9,arrow_delta=(g-1)/3,
            point_only=limits(g,R,g2))
    assert round(li['ppb'],1)==D('1.5') and round(li['rss_ppb'],1)==D('2.3')
    mu=dict(source='T83 1979 + T29, historical times in microseconds',mean_gamma=g2,dg=dg2,
            rest=t,drest=dt,predicted=g2*t,derror=rss([t*dg2,dt*g2]))
    obs={}
    for key,w,d in [('plus','64.419','.058'),('minus','64.368','.029'),('combined','64.378','.026')]:
        T,dT=map(D,[w,d]);rat=g2*t/T
        obs[key]=dict(lab=T,sigma=dT,excess=rat-1,
            rss=rat*rss([dT/T,dg2/g2,dt/t]),residual_sigma=(T-g2*t)/rss([dT,mu['derror']]))
    rect=[]
    for mult in (1,2,3,5):
        points=[state([a+mult*j*da for a,da,j in zip(u,du,s)]) for s in product([-1,1],repeat=4)]
        # R and beta are individually monotone, so a safe but slightly enlarged outer box.
        bot,top=min(x[0] for x in points),max(x[0] for x in points)
        vg,vg2=min(x[2] for x in points),max(x[2] for x in points)
        assert bot<1 and min(t[1] for t in points)>0
        d=limits(vg,top,g2+mult*dg2)
        bins={k:[(g2-mult*dg2)*(t-mult*dt)/(a['lab']+mult*a['sigma'])-1,
                  (g2+mult*dg2)*(t+mult*dt)/(a['lab']-mult*a['sigma'])-1] for k,a in obs.items()}
        # For each sign these uncoupled upper and lower endpoints are outer bounds.
        rect.append(dict(multiples=mult,R_minus_1_ppb=[(bot-1)*10**9,(top-1)*10**9],
            ion_gamma=[vg,vg2],mean_upper=d['mean_high'],
            least_odd_m=2*int(((d['odd_lower']-1)/2).to_integral_value(rounding='ROUND_CEILING'))+1,
            high_speed_upper=d['high_speed_high'],muon_excess=bins,
            disjoint_outer=[n for n,w in bins.items() if w[0]>d['high_speed_high'] or w[1]<0]))
    return dict(kind='prior data, conditional consequence if calibrated common spectra are postulated',
        lithium=li,muon=mu,muon_observations=obs,sensitivity_rectangles=rect)
if __name__=='__main__':print(json.dumps(main(),indent=2,default=float))
