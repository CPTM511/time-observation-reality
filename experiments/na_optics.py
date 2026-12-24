"""Vary optical and kinematic inputs. Alpha is positive for negative polarizability."""
from na_fit import *
import itertools
def experiment(law={},**opts):
    pop=grid(**law)
    t,q=transmission_vis(False,pop,**opts)
    c=transmission_vis(True,pop,**opts)[1]
    a={}
    for key,v in zip(['q','c','s'],[abs(q),abs(c),c]):
        fitinfo=summarize(v,odd,even)
        a[key]={k:fitinfo[k] for k in ('sum','phase','train','scale')}
        a[key]['all']=norm(fit(v))
    cf=calibrated(abs(q),t)
    return dict(law=law,opts=opts,gap=a['q']['sum']-a['c']['sum'],Tmean=cf['ratio']['mean'],Trms=cf['frac_rms'],Tmae=cf['mae'],**a)
def runs():
    R={}
    for i,j,k in itertools.product(range(2),repeat=3):
        R['swap'+str(i)+str(j)+str(k)]=experiment(cross=['script','text'][i],alpha=[4.45,4.5][j],waist=[PW,TW][k])
    gridstress={'sd':(7.,11.),'mean':(153.,163.),'window':(.1,.2),'inter':(1,5,20)}
    for tag,opts in [('script',{}),('direct',BRANCH)]:
        for item,zz in gridstress.items():
            for z in zz:R[f'{tag}_{item}_{z}']=experiment({item:z},**opts)
        R[f'{tag}_continuous']=experiment(dict(mode='integral',nv=89,inter=8),**opts)
        for k,zz in dict(alpha=[4.,5.],level=[.9,1.1],abslevel=[.9,1.1]).items():
            for z in zz:R[f'{tag}_{k}_{z}']=experiment(**{**opts,k:z})
        for delta in (-50.,50.):
            for j in [-1,0,1,2]:
                w=np.array(opts.get('waist',PW))
                w[np.arange(3) if j<0 else j]+=delta
                R[f'{tag}_waist_{j}_{delta}']=experiment(**{**opts,'waist':w.tolist()})
    return R
def profile(cl,opts={}):
    m,v,w=grid()
    f,g,h,u,z=params(1,m,v,cl,alpha=1.,**opts)
    b=sp.i1e(.5*f)*sp.i1e(.5*h)
    base=2*b*w/(sp.i0e(.5*f)*sp.i0e(.5*g)*sp.i0e(.5*h)@w)[:,None]
    cache={}
    def row(alpha):
        if alpha not in cache:
            a=(middle(1,g,u*alpha,z)*base).sum(axis=1)[idx]
            cache[alpha]=[summarize(r,odd,even) for r in [abs(a),a]]
        return cache[alpha]
    def score(alpha,k):
        return row(alpha)[k]['train']
    search=np.unique(np.r_[np.linspace(-6.,6.,193),4.45,4.5,4.,5.])
    res=[]
    for k in range(2):
        a=np.array([score(h,k) for h in search])
        best=[]
        for low,high in [(-6.,6.),(0.,6.),(4.,5.)]:
            include=(search>=low)&(search<=high)
            s=search[include]
            b0=a[include]
            maxima=[j for j in range(1,len(s)-1) if b0[j]>=max(b0[j-1],b0[j+1])]
            refined=[so.minimize_scalar(lambda h:-score(h,k),bounds=(s[i-1],s[i+1]),method='bounded',options={'xatol':2.e-8}).x for i in maxima]
            refined.extend(so.minimize_scalar(lambda h:-score(h,k),bounds=seg,method='bounded',options={'xatol':2.e-8}).x for seg in [(s[0],s[1]),(s[-2],s[-1])])
            h=max([low,high,*refined],key=lambda h:score(h,k))
            v=row(h)[k]
            best.append(dict(a=h,train=v['train'],test=v['sum'],scale=v['scale'],phase=v['phase'],peaks=len(maxima)))
        res.append(dict(best=best,alpha=search,train=a,test=[row(h)[k]['sum'] for h in search]))
    return res
if __name__=='__main__':emit(dict(cases=runs(),Q=profile(False),C=profile(True)))
