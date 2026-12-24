"""Descriptive reanalysis of Zheng et al. (2023), Zenodo 8184043.
Paper references fractional shifts. Compare Fig2 suffix/header at source.
Nominal u on rows is used only for descriptive regressions unless stated.
"""
import numpy as np
from clock_io import fig,write,G_W,require
from wisconsin_pair import PAIRS

def line(x,y,u,free):
    X=np.column_stack([x,np.ones_like(x)]) if free else x[:,None]
    b,V=np.linalg.lstsq(X/u[:,None],y/u,rcond=None)[0],np.linalg.inv(X.T@(X/u[:,None]**2))
    r=(y-X@b)/u
    return dict(n=len(x),free_intercept=int(free),slope=b[0],u0=np.sqrt(V[0,0]),
                b=b[1]if free else None,u_b=np.sqrt(V[1,1])if free else None,
                red_chi=r@r/(len(y)-len(b)))

def main():
    h1,f1=fig(1)
    h2,f2=fig(2)
    h3,f3=fig(3)
    h4,f4=fig(4)
    fields=[]
    for i,(h,v)in enumerate(((h1,f1),(h2,f2),(h3,f3),(h4,f4)),1):
        for j in range(v.shape[1]):
            col=v[:,j];x=col[np.isfinite(col)]
            require(np.array_equal(col[:len(x)],x),f'leading finite rows {i}, {j}')
            fields.append(dict(figure=i,column=j+1,label=h[0][j],header_units=h[1][j],n=len(x),
                               min=x.min(),max=x.max()))
    write('figures',fields)
    require(np.nanmin(f1)>=0 and np.nanmax(f1)<=1,'probability')
    # Fig 2. Fit nominal y errors only. No raw temperature time series,
    # covariances or all shot-level controls. Preserve raw and axis indications.
    require(h2[1][15]==h2[1][12]=='1e-18','inspect dataset version')
    cal=[]
    for label,i,j,k,scale in [('a',0,2,3,100*10),('b',4,5,6,10),('c',7,8,9,1),('d',10,12,13,1),('e',14,15,16,1)]:
        x,y,u=f2[np.isfinite(f2[:,i])][:,[i,j,k]].T
        for free in (False,True):
            fit=line(x,y,u,free)
            # a: 10^-19/100 atoms, b: 10^-19/cm, c: 10^-18/K/cm,
            # d: 10^-19/percentage point, e: 10^-19/cm at operating depth
            cal.append(dict(panel=label,**fit,adjusted_unit_by_paper=scale*fit['slope'],
                       adjusted_u_by_paper=scale*fit['u0'],by_csv_units=(10 if label in 'de' else 1)*scale*fit['slope']))
    write('calibrations',cal)
    # Fig 3a. Already corrected blinded runs after offset removal.
    r,y,s=f3[:,3:].T
    require(np.array_equal(r,np.arange(1,15)), '14 reported runs')
    def avg(v):
        x=y[v];u=s[v];w=u**-2
        b=w@x/w.sum()
        red=w@((x-b)**2)/(len(x)-1)
        op=1/np.sqrt(w.sum());st=op*np.sqrt(max(red,1))
        all_u=np.hypot(st,2.5)
        return dict(n=len(x),gradient=b,u_stat_naive=op,red_chi=red,
                    u_stat_Birge=st,u_combined=all_u,GR=-G_W,anomaly=-b/G_W-1,
                    u_anomaly=all_u/G_W,z=(b+G_W)/all_u)
    m=avg(r>0)
    loo=[dict(omit=i,**avg(r!=i))for i in range(15)]
    write('blinded_runs',loo)
    require(np.isclose(m['red_chi'],1.16,atol=.005)and round(m['gradient'],1)==-12.4 and round(m['u_stat_Birge'],1)==.7,'published method')
    # Fig 3b, different grouping of the same experiment. Do not pool.
    x,yb,sb=f3[:4,:3].T
    A=np.array(PAIRS);xp=.25*(A[:,1]-A[:,0]);yp=-A[:,2]/100;sp=A[:,3]/100
    fit=[dict(data=d,**line(x0,y0,u0,b))for d,x0,y0,u0 in [('binned',x,yb,sb),('pairs',xp,yp,sp)]for b in (False,True)]
    write('group_fit',fit)
    # Fig 4 heights assume GR; check joint round-off envelopes.
    check=[]
    for k,(a,b,v,e)in enumerate(PAIRS):
        require(str((a,b))==h4[0][2*k],(a,b))
        calc=np.array([v,e])*.01/G_W
        z=f4[0,2*k:2*k+2];err=np.abs(calc-z)
        check.append(dict(edge=f'{a}{b}',height=calc[0],u=calc[1],figure=z[0],figure_u=z[1],
            diff=err[0],u_diff=err[1],consistent_figure_only=int(err.max()<=.005),
            consistent_joint=int(err.max()<=.005+.005/G_W)))
    write('height_check',check)
    print('Fig1 observation counts',np.isfinite(f1).sum(0))
    print('Fig2',[(e['panel'],e['adjusted_unit_by_paper'])for e in cal[::2]])
    print('Fig3',m,'omit range',min(t['gradient']for t in loo),max(t['gradient']for t in loo))
    print('group fit',fit[:2])
    print('Fig4',[(e['edge'],e['diff'],e['u_diff'],e['consistent_joint'])for e in check if not e['consistent_figure_only']])
if __name__=='__main__':main()
