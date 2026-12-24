"""Dago et al. (2020). Direct Gaussian dynamics. sigma in paper = our V / 2.
Order in columns: V11, V22, V12. Time measured as fraction of protocol duration.
The plots refer to the archived numerical data, not to individual readings."""
import csv,os,hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import minimize_scalar,brentq
from scipy.io import loadmat
from math import sqrt
base=Path(__file__).resolve().parent;data=base/'data'
out=base/'results';out.mkdir(exist_ok=True)
with (data/'files.csv').open()as h:files={r['filename']:r for r in csv.DictReader(h)}
def file(name):
    info=files[name]
    p=data/name
    if not p.is_file()and os.getenv('ESE_ORIGINAL'):
        folder=Path(os.getenv('ESE_ORIGINAL'));p=folder/name
        if not p.is_file():p=folder/('ese_'+name)
    assert p.is_file()and p.stat().st_size==int(info['size']),str(p)
    assert hashlib.md5(p.read_bytes()).hexdigest()==info['md5']
    return p
def save(name,titles,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='')as g:
        w=csv.writer(g,lineterminator='\n');c=titles.split();w.writerow(c)
        for r in rows:
            assert len(r)==len(c),r
            w.writerow([format(v,'.14g')if isinstance(v,(float,np.floating))else v for v in r])
    print(name,len(rows))
def fig(n):
    p=file(f'Figure_{n}.fig')
    return loadmat(p,simplify_cells=True)['hgS_070000']['children'][1]['children']
def curve(n,j):
    z=fig(n)[j]['properties']
    assert 'XData' in z and 'YData'in z
    return z['XData'],z['YData']
def arc(s,k=1.4):
    a=1+(k-1)*s*s*(3-2*s)
    b=6*(k-1)*s*(1-s)
    return a,b
def control(s,k=1.4,g=4.19,l=1.,mode='corrected'):
    t=np.clip(s,0.,1.)
    a,b=arc(t,k)
    u=g*b/(2*a)
    r=l/(1+(1+l)*(a-1))
    v,w=1/a,1+1/l-1/a
    if mode=='corrected':return a+u,(a-u)*r,v,w
    if mode=='published45':return a+u,a-u*r,v,w
    if mode=='published43':return a+u,(1-u/a)/(1+2/l-v),v,1+2/l-v
    if mode=='symmetric':return a+u,a+u,v,v
    raise ValueError(mode)
def covariance(k=1.4,g=4.19,l=1.,eps=.49,mode='corrected',until=1.,init=None,rtol=1e-11):
    def rhs(t,y):
        a,b,c=y
        m,n,*_=control(t,k,g,l,mode)
        return [(2-2*m*a-2*eps*n*c)/g,(2-2*n*b-2*eps*m*c)/g,
                (eps*(2-m*a-n*b)-(m+n)*c)/g]
    if init is None:init=[1,1/l,0]
    p=solve_ivp(rhs,[0,until],init,method='DOP853',atol=rtol*.02,rtol=rtol,dense_output=True,
                max_step=.025)
    assert p.success
    return p.sol
def elementary():
    jobs=[];rows=[]
    for k,g,l in [(1.4,4.19,1.),(1.5,4.19,1.),(1.3,2.,.5),(1.6,1.6,2.)]:
        for e in [0.,.2,.49,.85,-.49]:
            for m in ['corrected','published45','published43']+(['symmetric']if l==1 else []):
                F=covariance(k,g,l,e,m,3.)
                x=np.linspace(0,1,1001)
                C=F(x);T=F(1.)
                a,b,u,v=control(x,k,g,l,m)
                wanted=control(x,k,g,l)[2:]
                err=max(abs(C[0]-wanted[0]).max(),abs(C[1]-wanted[1]).max(),abs(C[2]).max())
                if m=='corrected':assert err<3e-10
                jobs.append([k,g,l,e,m,b[0],b[-1],b.min(),u[0],v[0],*T,1/k,1+1/l-1/k,err,
                             abs(C[2]).max(),C[0,-1]-1/k,F(3.)[0]-1/k])
                if k==1.4 and e==.49:
                    print(m,'K2',b[0],b[-1],b.min(),'V at end',T)
                    for s in np.linspace(0,3,301):
                        rows.append([m,s,*control(s,k,g,l,m),*F(s)])
    save('dynamics','kf Gamma k2i eps model k2_start k2_end k2_min nominal_V1 nominal_V2 V1_end V2_end V12_end target1 target2 max_error cross_max error1 error1_late',jobs)
    save('series','model s k1 k2 stated1 stated2 computed1 computed2 cross',rows)
def fig5():
    import pdfplumber
    f=data/'Dago_2020.pdf'
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='7bbb99dbffb11e0bb97a6fc512346d961c9182e103003bf7833440f37ed7af6e'
    results=[];pts=[]
    with pdfplumber.open(f)as pdf:
        page=pdf.pages[8];L=page.lines
        for i,w,st,idx in [(0,'K1',1.,0),(1,'K2',1.,1),(11,'sigma22',.5,3),(12,'sigma11',.5,2)]:
            X,Y=np.array(page.curves[i]['pts']).T
            if i<2:
                x0=L[9]['x0'];x1=L[29]['x0'];y0=L[37]['top'];y1=L[47]['top']
                y=(Y-y0)/(y1-y0)
            else:
                x0=L[74]['x0'];x1=L[94]['x0'];y0=L[100]['top'];y1=L[110]['top']
                y=.3+.2*(Y-y0)/(y1-y0)
            x=(X-x0)/(x1-x0)
            assert min(x)>0 and max(x)<1.
            for m in ['corrected','published43','published45']:
                pred=control(x,mode=m)[idx]*st
                err=pred-y
                results.append([w,m,len(x),np.sqrt(np.mean(err*err)),max(abs(err)),min(y),max(y)])
                if m=='corrected':
                    pts.extend([[w,j,*p]for j,p in enumerate(zip(x,y,pred,err))])
            print(*results[-3][0:5])
    save('figure5','quantity model points rms max_error minimum maximum',results)
    save('figure5_points','quantity j s y corrected difference',pts)
def speed():
    vals=[]
    for k in [1.05,1.1,1.2,1.3,1.4,1.5,1.541228,1.6,1.8,2.,2.3]:
        x=minimize_scalar(lambda t:2*arc(t,k)[0]**2/arc(t,k)[1],
                 method='bounded',bounds=(1e-7,.999999),options={'xatol':1.e-13})
        gcrit=x.fun
        c=2*(k-1)/k
        s0=x.x
        assert abs((1-2*s0)*arc(s0,k)[0]-12*(k-1)*s0**2*(1-s0)**2)<1.e-6
        vals.append([k,s0,gcrit,2*k/(k-1),1/gcrit,c/4])
    save('speed','kf bottleneck Gamma_cubic Gamma_free min_time_cubic min_time_free',vals)
if __name__=='__main__':elementary();fig5();speed()
