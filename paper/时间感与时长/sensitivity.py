"""Additional stress tests after the primary rank comparison.
A wild bootstrap on 42 rows is diagnostic, not a finite-sample guarantee."""
from dimension import *
def run():
    boot=[];scores=[];diagnostic=[]
    for scale in ['seconds','ratio','log','ranks']:
        Z=X[:,1:].copy();b=np.c_[np.ones(len(X)),X[:,0]];y=Y.copy()
        if scale=='ratio':y[:,1]/=X[:,0]
        if scale=='log':y[:,1]=np.log(y[:,1]);b[:,1]=np.log(b[:,1])
        if scale=='ranks':
            y=stats.rankdata(y,axis=0)
            b[:,1]=stats.rankdata(X[:,0])
            Z=stats.rankdata(Z,axis=0)
        W=residual(b,Z);W=np.linalg.qr(W)[0]
        full=np.hstack([np.linalg.qr(b)[0],W])
        I=np.eye(len(X));R=I-full@full.T;F=W@W.T
        H=y.T@F@y;S=y.T@R@y
        vals,U=eigh(H,S);w=U[:,0]
        base=(I-R)@y-np.outer(F@y@w,w@S)/(w@S@w)
        assert np.linalg.matrix_rank(W.T@base,tol=1e-9)==1
        rng=np.random.default_rng(90531);B=50000
        for code in (0,1,2):
            err=(y-base)/(R.diagonal()[:,None]**(.5*code))
            count=0
            for j in range(B//1000):
                vec=rng.choice([-1,1],size=(1000,len(X),1))
                a=base+vec*err
                mat=a.transpose(0,2,1)@(F-vals[0]*R)@a
                count+=np.sum((mat[:,0,0]>=0)&(np.linalg.det(mat)>=0))
            boot.append([scale,code,B,count,(count+1)/(B+1)])
    for j,label in enumerate(['passage','estimate']):
        f=fit(X,Y[:,j]);t=f['stud'];external=t*np.sqrt(35/(36-t*t))
        for i in range(len(X)):
            diagnostic.append([label,ref[i],f['pred'][i],f['res'][i],t[i],external[i],f['leverage'][i]])
        for tag in ['unrestricted','rank_one','constant']:
            es=[]
            for i in range(len(Y)):
                keep=np.arange(len(X))!=i
                z=X[keep];y=Y[keep]
                b=np.c_[np.ones(len(y)),z[:,0]]
                Y0=residual(b,y);Z0=residual(b,z[:,1:])
                A=np.linalg.lstsq(Z0,Y0,rcond=None)[0]
                V=Y0-Z0@A;S=V.T@V
                H=(Z0@A).T@(Z0@A)
                if tag=='rank_one':
                    w=eigh(H,S)[1][:,0]
                    A-=np.outer(A@w,w@S)/(w@S@w)
                D=np.linalg.lstsq(b,y-z[:,1:]@A,rcond=None)[0]
                p=X[i,1:]@A+np.r_[1,X[i,0]]@D if tag!='constant' else y.mean(0)
                es.append(p[j]-Y[i,j])
            e=np.array(es)
            scores.append([label,tag,np.mean(e*e),np.mean(abs(e))])
    save('wild','version power_twice n mc statistic',boot)
    save('rank_predict','outcome version mse mae',scores)
    save('residual_check','outcome row std_pred std_res studentized external leverage',diagnostic)
if __name__=='__main__':run()
