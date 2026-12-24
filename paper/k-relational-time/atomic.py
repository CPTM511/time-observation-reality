"""Reanalyse the panel-level public data of Schine et al., DOI 10.5281/zenodo.6626065."""
import csv,hashlib,json,zipfile
from pathlib import Path
from itertools import product
import numpy as np
from scipy.optimize import least_squares,brentq,minimize_scalar
root=Path(__file__).resolve().parent
out=root/'results';out.mkdir(exist_ok=True)
path=root/'raw'/'6626065-dataset.zip'
meta=json.loads((path.parent/'6626065.json').read_text())
assert meta["metadata"]["license"]["id"]=='cc-by-4.0'
assert 'md5:'+hashlib.md5(path.read_bytes()).hexdigest()==meta['files'][0]['checksum']

def panel(name):
    with zipfile.ZipFile(path) as ar:
        with ar.open('dataset/Fig'+name+'.txt') as f:
            return np.loadtxt(f,delimiter=',')
def write(name,cols,rows):
    cols=cols.split()
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(cols)
        for r in rows:
            assert len(r)==len(cols),(cols,r)
            w.writerow([format(x,'.12g')if isinstance(x,(float,np.floating)) else x for x in r])
    print(str(name),len(rows),flush=True)

def exponential(t,y,err,add,weighted):
    scale=err if weighted else np.ones(len(y))
    q=(lambda x: np.c_[np.exp(-t/x),np.ones(len(t))]) if add else lambda x:np.exp(-t/x)[:,None]
    def prof(tau,back=False):
        X=q(tau)
        ab=np.linalg.lstsq(X/scale[:,None],y/scale,rcond=None)[0]
        if not back:return np.sum(((X@ab-y)/scale)**2)
        u=(X@ab-y)/err
        par=np.r_[ab,tau]
        J=np.c_[X,X[:,0]*t*ab[0]/(tau**2)]/scale[:,None]
        inv=np.linalg.pinv(J.T@J)
        sigma=(1. if weighted else np.sum(((X@ab-y)/scale)**2)/(len(t)-len(par)))
        return float(ab[0]),float(ab[1] if add else 0.),tau,np.sqrt(inv[-1,-1]*sigma),u@u
    # Optimise in log(seconds), verify local minima and boundaries.
    g=np.linspace(-4,6,96)
    loss=np.array([prof(np.exp(a))for a in g])
    candidates=[g[0],g[-1]]
    candidates+= [minimize_scalar(lambda z:prof(np.exp(z)),bounds=(g[i-1],g[i+1]),
                                method='bounded',options={'xatol':1.e-12}).x
                  for i in range(1,len(g)-1) if loss[i-1]>=loss[i]<=loss[i+1]]
    best=min(candidates,key=lambda a:prof(np.exp(a)))
    return prof(np.exp(best),True)

def fits():
    rows=[];pred=[];tau={}
    for name in ['4b_blue','4b_gray','4c_blue','4a_gray']:
        t,y,err=panel(name);t=t/1.e3
        for add,weighted in product([False,True],repeat=2):
            amp,off,l,se,wss=exponential(t,y,err,add,weighted)
            d=len(t)-2-int(add)
            loo=[]
            for j in range(len(t)):
                ok=np.arange(len(t))!=j
                a,c,s,_,_=exponential(t[ok],y[ok],err[ok],add,weighted)
                yh=a*np.exp(-t[j]/s)+c
                loo.append([s,((yh-y[j])/err[j])**2])
                pred.append([name,int(add),int(weighted),t[j],y[j],err[j],s,yh,loo[-1][1]])
            lo,hi=np.min(loo,0)[0],np.max(loo,0)[0]
            wr=np.sqrt(np.mean(loo,0)[1])
            rows.append([name,int(add),int(weighted),amp,off,l,se,wss,d,wss/d,lo,hi,wr])
            if weighted:
                print(name,int(add),*[round(z,5)for z in (l,se,wss,d,lo,hi,wr)])
                tau[name,add]=l
    write("decays","panel offset weight amp constant tau_s conditional_SE weighted_SSE df SSE_per_df delete_min delete_max CV_scaled_RMS",rows)
    write("decays_loo","panel offset weight t_s y err refit_tau test_prediction test_error_scaled_sq",pred)
    inferred=[]
    for o in (False,True):
        b=tau['4b_blue',o];c=tau['4c_blue',o];z=tau['4b_gray',False]
        inferred.append([int(o),b,c,z,2*b,1/(1/c-1/z)])
    print(inferred)
    write('implied','offset tau_PP tau_PZ2 tau_ZZ via_PP via_PZ2',inferred)

def shape():
    answer=[]
    for k,j in [('4d','4e'),('4f','4g')]:
        x,p=panel(k);z,p2=panel(j)
        assert np.array_equal(p,p2)
        for mode,xx in [('X',x),('X_sq',x*x),('Z',z)]:
            D=np.c_[np.ones(len(xx)),xx]
            b=np.linalg.lstsq(D,p,rcond=None)[0]
            r=p-D@b
            corr=np.corrcoef(p,xx)[0,1]
            answer.append([k,j,len(p),mode,corr,b[0],b[1],np.sqrt(np.mean(r*r)),
                           np.corrcoef(x*x,z)[0,1],np.std(z-np.polyval(np.polyfit(x*x,z,1),x*x))])
    write("shapes","X_panel Z_panel count predictor Pearson intercept slope rms corr_sq_Z residual_Z_from_sq",answer)

def initial():
    pop,sig,raw=panel('3a')
    x,y,err=panel('3b')
    results=[]
    for weighted in [True,False]:
        for shift in [True,False]:
            X=np.c_[np.cos(2*x),np.sin(2*x)]
            if shift:X=np.c_[X,np.ones(len(x))]
            wt=err if weighted else np.ones(len(x))
            beta=np.linalg.lstsq(X/wt[:,None],y/wt,rcond=None)[0]
            amp=np.linalg.norm(beta[:2])
            wss=np.sum(((y-X@beta)/err)**2)
            results.append([int(weighted),int(shift),amp,beta[2] if shift else 0.,wss,
                            pop[0]+pop[3],raw[0]+raw[3],(pop[0]+pop[3]+amp)/2])
    print('fig3 contrast fit',results[0])
    write("preparation","weight offset C constant weighted_SSE P_corrected P_raw F_no_loss_adjustment",results)

if __name__=='__main__':
    print('public archive SHA-256',hashlib.sha256(path.read_bytes()).hexdigest())
    initial();fits();shape()
