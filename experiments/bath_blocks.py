"""Finite trajectory uncertainty. Block and file resampling condition on first four training files. Not iid window trials."""
from bath_analysis import *
def quant(o):
    return np.quantile(o,[.025,.5,.975],axis=0)
def summarize(a):
    v=a[...,:8];w=change(v)
    return dict(**{k:quant(u)for k,u in w.items()},success=quant(a[...,8]))
def block(v,a,l=100,seconds=120,reps=12000):
    rng=np.random.default_rng(SEED)
    w=np.array(a['weights'])/50
    sub=v[list(TEST)].reshape(len(TEST),-1,seconds*100)
    m=np.stack([mom(z,l)for z in sub])
    r=square(m,w)/m[...,0,:1]
    t=table(sub,l,a['cut'])
    q=a['directions']['quartiles']
    b=np.array(q['train']['counts']);s=np.sign(b-rev(b))
    y=.5+t@s/(2*t.sum(-1))
    p=np.concatenate((r,y[...,None]),axis=2)
    nf,nb,_=p.shape
    ft=p.mean(1)
    fj=rng.integers(nf,size=(reps,nf))
    bj=rng.multinomial(nb,[1/nb]*nb,size=(reps,nf))
    # resample blocks independently within each file
    vb=np.einsum('ijk,jkl->il',bj,p)/(nb*nf)
    # resample files only, with all windows
    whole=np.column_stack((np.array(a['each']['MSE'])[list(TEST)],np.array([z['success']for z in q['each']])[list(TEST)]))
    vf=whole[fj].mean(1)
    # also hierarchical
    vh=sum(np.einsum('ik,ikl->il',bj[:,i],p[fj[:,i]])for i in range(nf))/(nb*nf)
    # reference nulls, independent mirror mix and blockwise random reversal.
    def mirror(m,emp):
        tv,h=overlap(m)
        ow,oh=overlap(emp)
        u=.5+m@s/(2*m.sum(-1))
        target=.5+emp@s/(2*emp.sum())
        return dict(TV=quant(tv),H2=quant(h),success=quant(u),observed=[ow,oh,target],upper_tails=(1+np.array([np.sum(tv>=ow),np.sum(h>=oh),np.sum(u>=target)]))/(1+reps))
    rr=rng.integers(2,size=(reps,nf*nb))@t.reshape(-1,t.shape[-1])
    tt=t.sum((0,1)); mirrors=mirror(rr+rev(tt-rr),tt)
    tp=np.array(q['test']['counts'])
    iid=mirror(rng.multinomial(tp.sum(),(tp+rev(tp))/(2*tp.sum()),size=reps),tp)
    # exact mirror randomization over whole files if each file were independently reversible
    arow=np.abs(np.array([x['win']-x['loss']for x in q['each']])[list(TEST)])
    import itertools
    z=np.array(list(itertools.product([-1,1],repeat=nf)))@arow
    cmp=q['test']['win']-q['test']['loss']
    return dict(seconds=seconds,reps=reps,files=summarize(vf),inside=summarize(vb),nested=summarize(vh),mirror=mirrors,iid=iid,fullmirror=dict(scores=z,observed=cmp,upper_tail=np.mean(z>=cmp)),blocks_summary=dict(n=m[...,0,0],success=y,**change(r)),trimmed=dict(**change(ft.mean(0)[:8]),success=y.mean()))
if __name__=='__main__':
    a=json.load(open('bath_analysis.json'))['primary'][0]
    v=center(data()[0])
    put([block(v,a,seconds=sec) for sec in [120,30,60,300,600,900,1800]])
