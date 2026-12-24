"""Digitize the two arXiv versions of Moreva et al., 1710.00707 (2017).
Run photon.py /path/to/v1.pdf /path/to/v2.pdf .
No raw clicks, error model, or repeated experiments inferred from the plots."""
from ledger import write
from pypdf import PdfReader
import sys,hashlib,re
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from math import sin, cos, pi

def table(reader):
    s=reader.pages[4].extract_text().split('TABLE I')[0]
    t=re.findall(r'(\d\.\d)\s+(\d\.\d\d\d)\s+(\d\.\d\d\d)\s+±\s+(\d\.\d\d\d)\s+≈\s+(\d+)',s)
    assert len(t)==3
    return [tuple(map(float,row)) for row in t]
def theory(x):return 2*np.cos(2*x)-np.cos(4*x)
def infer(t):
    rows=[]
    for x,p,y,e,z in t:
        ang=brentq(lambda u:theory(u)-p,*((0,pi/6)if x<=.5 else (pi/6,pi/3)))
        L,U=x-.05,x+.05
        vals=[theory(L),theory(U),theory(np.clip(pi/6,L,U))]
        assert min(vals)<=p<=max(vals)
        rows.append([x,p,y,e,z,(y-1)/e,(y-1-.0005)/(e+.0005),(y-1+.0005)/(e-.0005),
                     theory(x),ang,min(vals),max(vals),(y-p)/e,(y-theory(x))/e,(y-1.5)/e])
        print(x,p,y,'ratios',np.round(rows[-1][5:10],6))
    write('panelI','phase theory_printed K bar quoted_z ratio ratio_lo ratio_hi formula implied_phase possible_lo possible_hi pull_printed pull_formula pull_vs_ceiling',rows)
def center(c,w,threshold):
    x,y=w
    a=c[max(0,y-5):y+6,x-5:x+6]
    r,s=np.where(a>threshold)
    assert len(r)>=2,(x,y,threshold,np.max(a))
    z=a[r,s]
    return x-5+s@z/z.sum(),max(0,y-5)+r@z/z.sum(),len(z)
def fig3(pic):
    a=np.asarray(pic,dtype=float)
    assert a.shape[:2]==(607,393)
    R,G,B=a.transpose(2,0,1)
    score=[R-np.maximum(G,B), B-np.maximum(R,G),G-np.maximum(R,B),B-G+(.45*(R-G))]
    # Clockwise order of colored series in figure: --, +-, ++, -+ (a first).
    levels=[(80,105,125),(75,95,115),(33,43,53),(80,105,130)]
    Y=[[15,27,63,110,164,219,249,260],[260,255,221,163,123,70,46,19],
       [353,352,380,433,472,520,554,564],[564,558,527,485,432,382,341,347]]
    X=np.array([61,81,137,196,248,298,345,378])
    rows=[];final=[]
    for i in range(8):
        raw=[]
        for j in range(4):
            lower=j>=2
            x0=43 if lower else 45
            y0=564.5 if lower else 260.5
            xm=374.5 if lower else 376.5
            ym=333.5 if lower else 31
            estimates=[]
            for z in levels[j]:
                x,y,n=center(score[j],(X[i]-2*lower,Y[j][i]),z)
                ph=(x-x0)/(xm-x0)*1.5
                q=(y0-y)/(y0-ym)*.5
                rows.append([i+1,['--','+-','++','-+'][j],z,x,y,n,ph,q])
                estimates.append((ph,q))
            raw.append(estimates)
        p=np.array(raw)
        t=p[:,:,0].mean()
        u,v,w,z=p[:,1,1]
        assert min(u,v,w,z)>-0.004
        total=u+v+w+z
        C=(u+w-v-z)/total
        pred=.5*np.array([cos(t)**2,sin(t)**2,cos(t)**2,sin(t)**2])
        row=[i+1,t,*p[:,1,1],total,u+z,v+w,(v+w)/total,(z+w)/total,C,cos(2*t),C-cos(2*t),
             np.max(abs(p[:,1,1]-pred)),np.max(np.ptp(p[:,:,1],axis=1)),np.ptp(p[:,:,0])]
        final.append(row)
        print(i+1,np.round([t,total,u+z,v+w,C,C-cos(2*t)],5))
    write("fig3pixels","point a_b cut x y pixels phase ordinate",rows)
    write("fig3","point angle mm pm pp mp total minus_first plus_first Aplus Bplus corr ideal gap largest_prob_residual maxcut_yrange angle_range",final)
    # Descriptive fits to rounded image coordinates. Compare fixed fair marginal,
    # free input imbalance and a normalized detector model with constant weights.
    from scipy.optimize import least_squares
    a=np.array(final)
    t=a[:,1]
    baseline=np.c_[np.cos(t)**2,np.sin(t)**2,np.cos(t)**2,np.sin(t)**2]/2
    obs=a[:,2:6].copy()
    def fitted(theta):
        if len(theta)==0:return baseline
        if len(theta)==1:w=[theta[0],-theta[0],-theta[0],theta[0]]
        if len(theta)==2:
            r,s=theta
            w=[r+s,-r+s,-r-s,r-s]
        if len(theta)==3:w=[*theta,0]
        z=np.exp(w)*baseline
        return z/z.sum(axis=1)[:,None]
    rows=[]
    for n in range(4):
        def fit(indices):
            if n==0:return []
            return least_squares(lambda x:(fitted(x)[indices]-obs[indices]).ravel(),np.zeros(n),
                                xtol=1e-13,gtol=1e-13,ftol=1e-13).x
        p=fit(np.arange(8))
        resid=obs-fitted(p)
        cv=np.array([obs[i]-fitted(fit(np.arange(8)!=i))[i]for i in range(8)])
        rows.append([n,*p,*['']*(3-n),np.mean(resid**2)**.5,np.max(abs(resid)),np.mean(cv**2)**.5,np.max(abs(cv))])
    write("fig3fits","parameters par1 par2 par3 rms maxabs loo_rms loo_maxabs",rows)
def fig4(pic,ver,t):
    a=np.array(pic,dtype=float)
    R,G,B=a.transpose(2,0,1)
    if ver==1:
        assert a.shape[:2]==(520,756)
        coords=[(220,333),(482,61),(657,269)]
        ticks=[131.5,218.5,306.5,394,480.5,568.5,656.5]
        yellow,peak=427,84
    else:
        assert a.shape[:2]==(634,938)
        coords=[(271,406),(594,72),(809,328)]
        ticks=[162,269.5,378,485,592,701,808.5]
        yellow,peak=523,100
    c,m=np.polyfit(ticks,.1*np.arange(1,8),1)
    rows=[]
    for i,(x,y)in enumerate(coords):
        for level in (55,85,115):
            xx,yy,n=center(R-np.maximum(G,B),(x,y),level)
            K=1+.5*(yellow-yy)/(yellow-peak)
            # sensitivity to independent +-2 pixels on both y anchors and the dot
            lo=K-2/(yellow-peak)
            hi=K+2/(yellow-peak)
            rows.append([ver,i+1,level,xx,yy,n,c*xx+m,K,K-t[i][2],lo,hi,t[i][2],lo-.0005<=t[i][2]<=hi+.0005])
    return rows
def run():
    t=None;rows=[]
    for i,path in enumerate(sys.argv[1:],1):
        ver=hashlib.sha256(open(path,'rb').read()).hexdigest()
        assert ver==['0cc12ed5947da386f32dacdd6a31f4a5045c4e7fe38c85b4d5b7ab4297f8957a',
                     'b17ac403d683c6e92388b33df75f29532209f9b2efe79a64be324cb992605aaa'][i-1]
        r=PdfReader(path)
        if i==1:t=table(r);infer(t)
        else:assert t==table(r)
        z=[im.image.convert("RGB") for im in r.pages[3].images]
        if i==1:fig3(z[1]);q=np.array(z[1])
        else:assert np.array_equal(np.array(z[1]),q)
        rows+=fig4(z[0],i,t)
    assert len(rows)==18
    write('fig4','version point cut x y pixels phase K_from_axis difference low high printed match',rows)
if __name__=='__main__':run()
