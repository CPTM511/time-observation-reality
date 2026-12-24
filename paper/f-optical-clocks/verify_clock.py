"""Independent recalculation from the available public figures/daily table,
and generic linear programming without path enumerations or drift envelope.
Run *after* ptb.py, wisconsin.py, clock_network.py and minimax.py.
"""
import csv
from zipfile import ZipFile
from decimal import Decimal as D, getcontext
from datetime import datetime
from fractions import Fraction
from scipy.optimize import linprog
import numpy as np
from clock_io import require,RAW,OUT
from wisconsin_pair import PAIRS
getcontext().prec=45
def rows(name):
    return list(csv.DictReader((OUT/(name+'.tsv')).read_text().splitlines(),delimiter='\t'))
def compare(x,y,scale=1.e-7):
    if abs(float(x)-float(y))>scale:raise ArithmeticError((x,y))
def daily():
    with ZipFile(RAW/'ptb-clock.zip')as z:
        t=[r.split(';')for r in z.read('ratio_data.csv').decode().splitlines()[6:] if r]
        samples=sorted(p for p in z.namelist()if p[0]=='2')
        recorded=rows('day_audit')
        for k,p in enumerate(samples):
            a=[D(v.decode())*D('1e17') for v in z.read(p).splitlines()]
            require(p.startswith(datetime.strptime(t[k][0],'%d.%m.%Y').strftime('%Y%m%d')),'date')
            compare(sum(a)/len(a)-D(t[k][2]),recorded[k]['mean_minus_table'],1e-9)
            require(len(a)==int(recorded[k]['n']),'readable observations')
    n=len(t);R=range(n)
    z=[D(r[2])for r in t]
    g=[int(r[1]=='Remote')for r in t]
    w=[D(1)/D(r[11])**2 for r in t]
    m=sum(w[i]*z[i] for i in range(5))/sum(w[:5])
    bd=(sum(w[i]*(z[i]-m)**2 for i in range(5))/4).sqrt()
    adj=[bd if i<5 else D(1) for i in R]
    w=[w[i]/adj[i]**2 for i in R]
    def cov(i,j):
        # explicit off-diagonal entries
        idx=[4,7]+([5,8,10] if t[i][1]==t[j][1] else [])+([3] if i==j else [])
        return adj[i]*adj[j]*sum(D(t[i][a])*D(t[j][a]) for a in idx)
    w=[(2*g[i]-1)*w[i]/sum(w[j]for j in R if g[i]==g[j])for i in R]
    c=D('299792458')**2/D(10)**17
    u=c*sum(w[i]*w[j]*cov(i,j) for i in R for j in R).sqrt()
    value=c*sum(w[i]*z[i]for i in R)
    target=rows('ptb_models')[0]
    compare(value,target['U'],2e-9);compare(u,target['u'],2e-11)
    print('Decimal',float(value),float(u))
    days=np.array([datetime.strptime(v[0],'%d.%m.%Y').toordinal()for v in t])
    design=np.column_stack([g,np.eye(15)])
    increments=np.column_stack([np.zeros(14),np.diff(np.eye(15),axis=0)])
    X=np.vstack([design,-design,increments,-increments])
    y=np.array(z,float);err=np.array([float(adj[i]*D(r[11])) for i,r in enumerate(t)])
    for r in rows('bias_envelope'):
        q=float(r['q']);L=float(r['L'])
        b=np.r_[y+q*err,-y+q*err,L*np.diff(days),L*np.diff(days)]
        for sign in (1,-1):
            f=linprog(np.eye(16)[0]*sign,A_ub=X,b_ub=b,bounds=(None,None),method='highs')
            require(f.success==(r['feasible']=='1'),(r,f.message))
            if f.success:compare(sign*f.fun*float(c),r['low_U' if sign==1 else 'high_U'],2.e-6)
    print('Drift LP',2*len(rows('bias_envelope')))
def figures():
    table=list(csv.reader((RAW/'8184043-Fig3.csv').read_text().splitlines()))[2:]
    r=[(D(v[4]),D(v[5]))for v in table]
    W=sum(1/u**2 for y,u in r)
    m=sum(y/u**2 for y,u in r)/W
    red=sum(((y-m)/u)**2 for y,u in r)/13
    t=rows('blinded_runs')[0]
    compare(m,t['gradient'],1e-10);compare(red,t['red_chi'],1e-11)
    compare((red/W+D('6.25')).sqrt(),t['u_combined'],1e-11)
    print('Wisconsin',float(m),'chi2/dof',float(red))
def graph():
    I=np.eye(5)
    B=np.array([I[a-1]-I[b-1]for a,b,v,u in PAIRS])
    h=np.array([(b-a)/4 for a,b,v,u in PAIRS])
    y,u=np.array([r[2:]for r in PAIRS]).T/100
    A=np.vstack([B,-B]);U=np.tile(u,2);d=np.r_[y,-y]
    sol=linprog(np.eye(6)[-1],np.column_stack([A,-U]),d,bounds=(None,None))
    require(sol.success,'LP')
    compare(sol.fun,rows('cycles')[0]['q'],1.e-10)
    n=0
    for row in rows('rate_bounds'):
        t=float(Fraction(row['exact']))
        i,j=map(int,row['edge'].split('-'))
        for bit,key in [(1,'low'),(-1,'high')]:
            res=linprog((I[i-1]-I[j-1])*bit,A,d+U*t,bounds=(None,None))
            require(res.success,'feasible')
            compare(res.fun*bit,row[key],1e-9);n+=1
    for v in rows('witness'):
        x=[Fraction(v[f'x{k}_1e21'])for k in range(1,6)]
        for a,b,y0,u0 in PAIRS:
            require(abs(x[a-1]-x[b-1]-y0)<=u0*Fraction(v['q']),'certificate')
    for row in rows('robust_slope'):
        f=float(row['known_independent_variance_share'])
        ww=np.array([float(b['w'])for b in rows('robust_slope_certificate')if b['f']==row['known_independent_variance_share']])
        v=f*np.diag(u*u)+(1-f)*np.outer(u,u)
        compare(ww@h,1,1e-10)
        g=v@ww
        compare((ww@g)**.5,row['optimal_rmse'],1e-10)
        require(np.min(g-(ww@g)*h)>-1e-8 and min(ww)>=-1e-11,'KKT')
    print('Network LP',n+1,'rational witnesses',len(rows('witness')))
if __name__=='__main__':daily();figures();graph()
