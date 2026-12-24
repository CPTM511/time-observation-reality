"""Open archive time_data.csv. Numerical replication, slope and prediction checks.
Fairclough, Ogden & Baker (2024), CC BY 4.0, doi:10.24377/LJMU.d.00000195.
All row references below count the first non-header row as one."""
from pathlib import Path
import hashlib,csv
import numpy as np
from scipy import stats
base=Path(__file__).resolve().parent
out=base/'results';out.mkdir(exist_ok=True)
src=base/'data'/'time_data.csv'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7dccc90cb01893d91961740df1b1310637a37aafa5ea6286f0129f25579035f6'
raw=np.genfromtxt(src,delimiter=',',skip_header=1)
assert raw.shape==(44,8)
ids=np.arange(1,len(raw)+1)
names=['estimate','passage','seconds','block','falls','moves','SCL','HR']
complete=np.isfinite(raw).all(axis=1)
U=raw[complete];ref=ids[complete]
X=U[:,[2,4,5,6,7]]
Y=U[:,[1,0]]
target=[
 [[-.204,.411,.292,-.413,-.328],[-1.310,2.463,1.807,-2.677,-1.924],[.910,.793,.848,.926,.762]],
 [[.358,-.311,.196,.028,.193],[2.345,-1.996,1.253,.190,1.232],[.926,.886,.885,.988,.878]]]
def save(name,fields,data):
    with open(out/(name+'.csv'),'w',encoding='utf8',newline='')as h:
        w=csv.writer(h,lineterminator='\n');cols=fields.split();w.writerow(cols)
        for row in data:
            assert len(cols)==len(row),row
            w.writerow([format(s,'.13g')if isinstance(s,(float,np.floating))else s for s in row])
    print(name,len(data))
def checked():
    rows=[]
    for j,n in enumerate(names):
        x=raw[np.isfinite(raw[:,j]),j]
        rows.append([n,len(x),x.mean(),x.std(ddof=1),x.min(),np.median(x),x.max()])
    z=raw[:,0]-raw[:,2];x=z[np.isfinite(z)]
    rows.append(['difference',len(x),x.mean(),x.std(ddof=1),x.min(),np.median(x),x.max()])
    save('summary','variable n mean sd low median high',rows)
    r=[[],[-.503],[-.202,.246],[.263,-.347,-.010],[.096,.349,.274,.108],
        [-.301,.197,-.038,.043,.146],[-.045,-.024,.002,.346,.181,.075]]
    order=[1,0,2,4,5,6,7];rows=[]
    for i,v in enumerate(order):
        for j,w in enumerate(order[:i]):
            p=raw[:,[v,w]];p=p[np.isfinite(p).all(axis=1)]
            a,b=stats.pearsonr(*p.T)
            rows.append([names[v],names[w],r[i][j],len(p),a,b,
                         np.corrcoef(U[:,v],U[:,w])[0,1],int(abs(a-r[i][j])<.0005)])
    save('pairwise','first second printed n observed p_two complete reproduced',rows)
    rows=[]
    for j,(n,F,R,adj)in enumerate([(37,2.85,.32,.28),(39,2.69,.29,.24)]):
        df=n-6
        for f in [F-.005,F,F+.005]:
            r=5*f/(df+5*f)
            rows.append([['passage','estimate'][j],n,f,stats.f.sf(f,5,df),R,r,adj,1-(1-r)*(n-1)/df])
    save('consistency','target n F p R_paper R_implied adj_paper adj_implied',rows)
def fit(X,y):
    Z=np.column_stack([np.ones(len(X)),X])
    inv=np.linalg.inv(Z.T@Z)
    b=inv@(Z.T@y);f=Z@b;u=y-f;ss=u@u;nu=len(y)-len(b)
    H=(Z@inv*Z).sum(axis=1)
    G=inv@Z.T;se=np.sqrt(ss/nu*inv.diagonal())
    H3=np.linalg.norm(G*(u/(1-H)),axis=1)
    t=b/se
    L=1-ss/((y-y.mean())@(y-y.mean()))
    partial=t/np.sqrt(nu+t*t)
    z=b[1:]*X.std(axis=0)/y.std()
    tol=1/(np.sum((X-X.mean(axis=0))**2,axis=0)*inv.diagonal()[1:])
    F=L*nu/((1-L)*(len(b)-1))
    rv=ss/nu
    return {'coef':b[1:],'std':z,'t':t[1:],'p':stats.t.sf(abs(t[1:]),nu)*2,'R2':L,
        'adj':1-(1-L)*(len(y)-1)/nu,'F':F,'F_p':stats.f.sf(F,len(b)-1,nu),
        'hc3':H3[1:],'p_hc3':stats.t.sf(abs((b/H3)[1:]),nu)*2,'tolerance':tol,
        'partial':partial[1:],'pred':stats.zscore(f,ddof=1),'res':u/np.sqrt(rv),
        'stud':u/np.sqrt(rv*(1-H)),'press':u/(1-H),'leverage':H}
def exact():
    rows=[];leave=[];filters=[]
    for j,name in enumerate(['passage','estimate']):
        f=fit(X,Y[:,j])
        for i,var in enumerate(['seconds','falls','moves','SCL','HR']):
            rows.append([name,var,len(Y),f['R2'],f['adj'],f['F'],f['F_p'],
                         *[f[k][i]for k in ['coef','std','t','p','hc3','p_hc3','tolerance','partial']]])
        for measure in ['res','stud']:
            for again in [False,True]:
                keep=np.ones(len(Y),dtype=bool)
                while True:
                    v=fit(X[keep],Y[keep,j])
                    flag=(abs(v[measure])>3)|(abs(v['pred'])>3)
                    if not np.any(flag):break
                    keep[keep]=~flag
                    if not again:break
                z=fit(X[keep],Y[keep,j])
                measured=np.array([z['std'],z['t'],z['tolerance']])
                filters.append([name,measure,int(again),' '.join(map(str,ref[~keep])),
                               keep.sum(),z['F'],z['R2'],np.max(abs(measured-target[j]))])
        for i in range(len(Y)):
            mask=np.arange(len(Y))!=i
            z=fit(X[mask],Y[mask,j])
            leave.append([name,ref[i],f['leverage'][i],f['press'][i],
                         z['R2'],z['F_p'],*z['std'],*z['p']])
    save('ols','outcome predictor n R2 adjusted F F_p coefficient std t p HC3_se HC3_p tolerance partial',rows)
    save('omitting_one','outcome row leverage error R2 F_p b1 b2 b3 b4 b5 p1 p2 p3 p4 p5',leave)
    save('filters','outcome residual repeat removed n F R2 max_table_difference',filters)
def loo():
    scores=[];leave=[]
    for j,name in enumerate(['passage','estimate']):
        y=Y[:,j]
        for k in [0,1,3,5]:
            f=fit(X[:,:k],y)['press']if k else (y-y.mean())*len(y)/(len(y)-1)
            actual=np.array([y[i]-np.r_[1,X[i,:k]]@np.linalg.lstsq(np.c_[np.ones(len(y)-1),np.delete(X[:,:k],i,axis=0)],np.delete(y,i),rcond=None)[0]for i in range(len(y))])
            assert np.max(abs(actual-f))<1.e-8
            scores.append([name,k,np.mean(f*f),np.mean(abs(f)),ref[abs(f).argmax()],abs(f).max()])
            for i in range(len(y)):
                keep=np.arange(len(y))!=i
                v=y[keep]
                u=fit(X[keep,:k],v)['press']if k else (v-v.mean())*len(v)/(len(v)-1)
                leave.append([name,k,ref[i],np.mean(u*u),np.mean(abs(u))])
    save('prediction','outcome n_predictors mse mae worst_row max_abs_error',scores)
    save('prediction_loo','outcome n_predictors omitted mse mae',leave)
if __name__=='__main__':checked();exact();loo()
