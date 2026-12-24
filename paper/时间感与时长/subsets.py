"""Reverse audit: all row deletions of stated size. This search cannot identify
historical choices. It must not be used to select a preferred statistic."""
from trials import *
from itertools import combinations,islice
def check(j,k):
    n=len(X)-k
    lab=['passage','estimate'][j]
    z=stats.zscore(np.c_[X,Y[:,j]])
    A=z[:,:,None]*z[:,None,:]
    best=np.full(4,np.inf);count=np.zeros(4,int);ids=[None]*4
    it=combinations(range(len(z)),k)
    total=0;fmin=1e100;fmax=0.;mn=1e100;mx=-1e100;sig=0
    while True:
        t=np.array(list(islice(it,4096)))
        if not len(t):break
        total+=len(t)
        rem=z.sum(0)-z[t].sum(axis=1)
        S=A.sum(0)-A[t].sum(axis=1)-rem[:,:,None]*rem[:,None,:]/n
        std=np.sqrt(S.diagonal(axis1=1,axis2=2))
        C=S/std[:,:,None]/std[:,None,:]
        inv=np.linalg.inv(C[:,:5,:5]);r=C[:,:5,-1]
        b=(inv@r[:,:,None])[:,:,0];w=(b*r).sum(axis=1)
        tol=1/inv.diagonal(axis1=1,axis2=2)
        tt=b*np.sqrt((n-6)*tol/(1-w[:,None]))
        vals=np.stack([b,tt,tol],axis=1)
        D=np.max(abs(vals-np.array(target[j])),axis=2)
        D=np.column_stack([D,D.max(axis=1)])
        count+=(D<.0005).sum(axis=0)
        for h in range(4):
            v=np.argmin(D[:,h])
            if D[v,h]<best[h]:best[h]=D[v,h];ids[h]=t[v].copy()
        F=w*(n-6)/(5*(1-w));fmin=min(min(F),fmin);fmax=max(max(F),fmax)
        ix=[3,1][j]
        mn=min(mn,b[:,ix].min());mx=max(mx,b[:,ix].max())
        sig+=np.sum(abs(tt[:,ix])>stats.t.isf(.025,n-6))
    rows=[];details=[]
    for i,label in enumerate(['beta','t','tolerance','joint']):
        used=np.arange(len(z));keep=~np.isin(used,ids[i])
        v=fit(X[keep],Y[keep,j])
        original=np.array([v['std'],v['t'],v['tolerance']])
        err=abs(original-np.array(target[j]))
        assert abs(best[i]-(err[i].max()if i<3 else err.max()))<2.e-9
        sub=' '.join(map(str,ref[ids[i]]))
        rows.append([lab,k,n,total,label,count[i],best[i],sub,v['F'],v['R2'],v['adj'],fmin,fmax,mn,mx,sig])
        if i==3:
            for x,key in enumerate(['seconds','falls','moves','SCL','HR']):
                details.append([lab,key,sub,original[0,x],original[1,x],original[2,x],v['p'][x],
                               *np.array(target[j])[:,x]])
    return rows,details
if __name__=='__main__':
    result=[];statsrows=[]
    for j,k in [(0,5),(1,3)]:
        a,b=check(j,k)
        result+=a;statsrows+=b;print(a[-1])
    save('set_audit','outcome removed n total metric matches smallest_max_diff closest F R2 adj Fmin Fmax min_beta max_beta num_p_lt_05',result)
    save('nearest','outcome predictor removed beta t tol p reported_beta reported_t reported_tol',statsrows)
