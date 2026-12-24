"""Secondary analysis of Zheng (2023), processed public files. CC BY 4.0.
DOI 10.5281/zenodo.8184043. The two local CSV files have only been renamed.
Methods in plan_t03.md. No raw spectroscopy or joint errors are assumed.
"""
from fractions import Fraction as F
from itertools import permutations,combinations
from pathlib import Path
from math import sqrt,fsum
import csv,re,json,hashlib
root=Path(__file__).resolve().parent
def source(k):
    h=json.loads((root/'clocksmeta.json').read_text())
    assert h['doi']=='10.5281/zenodo.8184043' and h['metadata']['license']['id']=='cc-by-4.0'
    cg=next(u['checksum'] for u in h['files'] if u['key']=='Fig%d.csv'%k)
    p=root/('qclock%d.csv'%k)
    assert cg=='md5:'+hashlib.md5(p.read_bytes()).hexdigest()
    with p.open(newline='') as f:return list(csv.reader(f))
def mean(y,w):
    assert len(y)==len(w)
    return fsum(t*r for t,r in zip(y,w))/fsum(w)
def grad(x):
    assert x[1][3:]==['','1e-19/cm','1e-19/cm']
    ids=[int(i[3]) for i in x[2:]]
    assert ids==list(range(1,15))
    y=[float(i[4]) for i in x[2:]]
    err=[float(i[5]) for i in x[2:]]
    w=[1/u**2 for u in err]
    mu=mean(y,w);se=1/sqrt(fsum(w));q=fsum(v*(u-mu)**2 for u,v in zip(y,w))
    a=q/(len(w)-1);adj=se*sqrt(max(1,a));tau=2.5
    ss=[1.5,1.2,1,1,.5,.1,.5]
    se2=sqrt(adj*adj+tau*tau)
    remove=[mean(y[:j]+y[j+1:],w[:j]+w[j+1:]) for j in range(len(w))]
    sy=[sqrt(sum(v*v for v in ss)),sum(ss)]
    dc=15.7+11.8+95.3
    return dict(unit='1e-19/cm',weighted=mu,unweighted=mean(y,[1]*14),raw_sem=se,chisq=q,df=13,
        reduced=a,inflated_sem=adj,total=se2,before_rounding_z0=-mu/se2,
        residual_z_gr=(mu+10.9)/se2,alpha=mu/(-10.9)-1,alpha_scale=se2/10.9,
        unweighted_sem=sqrt(sum((v-mean(y,[1]*14))**2 for v in y)/(14*13)),
        equal_error_sign_extreme_SE=adj+tau,per_run_systematic_added_wrong=sqrt(1/sum(1/(v*v+tau*tau) for v in err)),
        table1_gradient_correction=dc,table1_corrected=-135.2+dc,
        table1_quad_vs_common_sign=sy,z0_rebuilt=-mu/sqrt(adj**2+sy[0]**2),
        quadrature_at_common_sign=-mu/sqrt(adj**2+sy[1]**2),
        leave_one_out=remove,omitted_min=1+remove.index(min(remove)),omitted_max=1+remove.index(max(remove)),
        sem_needed_for_4p9=-mu/4.9,
        sys_needed_for_4p9=sqrt((mu/4.9)**2-adj**2),total_for_z0_rounding_interval=[-mu/4.95,-mu/4.85],
        rounding_check_z=[-mu/sqrt(adj**2+v**2) for v in (2.55,2.45)])
def fit(x,y,w,model):
    g=F(-109,10)
    if model in ['zero','GR']:return [F(0),g if model=='GR' else F(0),F(0)]
    xy=lambda k: sum(t*u**k*m for t,u,m in zip(w,x,y))
    xx=lambda k: sum(t*u**k for t,u in zip(w,x))
    if model=='same_sign_amplitude':return [xy(0)/xx(0),0,0]
    if model=='slope':return [0,xy(1)/xx(2),0]
    lo,hi={'intercept':(0,1),'quadratic':[1,2]}[model]
    a,b,c=xx(2*lo),xx(lo+hi),xx(2*hi)
    d,e=xy(lo),xy(hi);den=a*c-b*b;assert den>0
    u=[0,0,0];u[lo]=(d*c-e*b)/den;u[hi]=(e*a-d*b)/den
    return u
def compare(z):
    assert z[1][:3]==['cm','1e-19','1e-19']
    x,y,s=zip(*[[F(k) for k in v[:3]] for v in z[2:] if v[0]])
    assert len(x)==4 and all(t==(i+1)*F(1,4) for i,t in enumerate(x))
    tb={}
    for mode in ['equal','inverse_variance']:
        w=[F(1) if mode=='equal' else 1/(r*r) for r in s]
        u={}
        for m in ['zero','GR','same_sign_amplitude','slope','intercept','quadratic']:
            b=fit(x,y,w,m);pred=[]
            for j,t in enumerate(x):
                par=fit(*[v[:j]+v[j+1:] for v in (x,y,w)],m)
                pred.append(sum(a*t**k for k,a in enumerate(par)))
            err=[(v-r)**2 for v,r in zip(y,pred)]
            u[m]=dict(coefs=list(map(float,b)),pred=list(map(float,pred)),
                mse=float(sum(err)/4),rmse=sqrt(sum(err)/4),weighted_rmse=sqrt(sum(v*k for v,k in zip(err,w))/sum(w)))
        tb[mode]=u
    return tb
def heights(x):
    assert x[1]==['cm']*20 and len(x)==3
    d,s={},{}
    for j in range(0,20,2):
        i,k=map(int,re.fullmatch(r'\((\d), (\d)\)',x[0][j]).groups())
        assert i<k
        d[i,k]=F(x[2][j])*10;d[k,i]=-d[i,k]
        s[i,k]=s[k,i]=F(x[2][j+1])*10
    ns=range(1,6);E=list(combinations(ns,2))
    def total(z,c):return sum(z[a,b] for a,b in zip(c,c[1:]+c[:1]))
    C=[c for r in range(3,6) for c in permutations(ns,r) if c[0]==min(c) and c[1]<c[-1]]
    assert len(C)==37
    ratio=lambda c:abs(total(d,c))/total(s,c)
    raw=lambda c:abs(total(d,c))/len(c)
    arg=max(C,key=ratio);q=ratio(arg)
    def bounds(q):
        # h_i <= h_j + d_ij + q s_ij. Floyd-Warshall on the ordered entries.
        m={(i,j):(F(0) if i==j else d[i,j]+q*s[i,j]) for i in ns for j in ns}
        for k in ns:
            for i in ns:
                for j in ns:
                    m[i,j]=min(m[i,j],m[i,k]+m[k,j])
        assert all(m[i,i]==0 for i in ns)
        vals={i:m[i,5] for i in ns}
        assert all(abs(vals[i]-vals[j]-d[i,j])<=q*s[i,j] for i,j in E)
        return dict(heights_relative_to_5=list(map(str,vals.values())),
          range_mm={f'{a}{b}':[str(-m[b,a]),str(m[a,b])] for a,b in E})
    def qrev(i,j):
        # an extra edge constraint h_i - h_j <= 0
        other=[z for z in ns if z!=i and z!=j]
        paths=[(i,)+p+(j,) for r in range(4) for p in permutations(other,r)]
        rate=lambda z:sum(d[a,b] for a,b in zip(z,z[1:]))/sum(s[a,b] for a,b in zip(z,z[1:]))
        best=max(paths,key=rate)
        q2=max(q,rate(best))
        assert F(bounds(q2)['range_mm'][f'{i}{j}'][0])<=0
        return dict(q=str(q2),path=best)
    # equal spacing c >= 0, all 10 inequalities must intersect
    v={p:d[p]/(p[1]-p[0]) for p in E}
    w={p:s[p]/(p[1]-p[0]) for p in E}
    sep=max((abs(v[p]-v[r])/(w[p]+w[r]),p,r) for p,r in combinations(E,2))
    z=max([0]+[v[p]-sep[0]*w[p] for p in E])
    assert z==min(v[p]+sep[0]*w[p] for p in E)
    f=lambda t: max((abs(v[p]-t)/w[p],p) for p in E)
    assert f(z)[0]==sep[0]
    true=f(F(5,2))
    a=max(C,key=raw);tri=max(C[:10],key=raw)
    assert len(tri)==3
    return dict(unit='mm',n_cycles=len(C),
        observed={str(i)+str(j):[str(d[i,j]),str(s[i,j])] for i,j in E},
        min_factor=str(q),active_cycle=arg,closure_mm=str(total(d,arg)),closure_scale=str(total(s,arg)),
        q_bounds={str(t):bounds(t) for t in (q,F(1),F(2))},
        tie_or_reverse={str(i)+str(i+1):qrev(i,i+1) for i in range(1,5)},
        known_step=dict(mm='5/2',q=str(true[0]),worst=true[1]),
        unknown_step=dict(mm=str(z),q=str(sep[0]),active=sep[1:]),
        min_absolute_mm=str(raw(a)),active_abs_cycle=a,max_triangle_mm=str(3*raw(tri)),triangle=tri,
        max_error_mm=str(max(abs(d[p]-F(5,2)*(p[1]-p[0])) for p in E)))
def main():
    x=source(3);y=source(4)
    out=dict(status='secondary analysis of processed measurements, Zheng 2023',doi='10.5281/zenodo.8184043',
        gradient=grad(x),distance=compare(x),heights=heights(y))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
