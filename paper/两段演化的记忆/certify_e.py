"""Re-evaluate reported directions using integer coefficient arithmetic,
Sylvester's criterion and rigorous Arb bounds for the logarithms."""
from exact import *
from flint import ctx,arb
ctx.prec=110
den=10**13
# L's singleton subsets give G= [L_singleton | 1]/4.
Z=np.array(subs)
idx=[int(np.where((Z==row).all(axis=1))[0][0])for row in np.eye(4)]
U=np.column_stack([L.reshape(324,14,204)[:,idx].reshape(1296,204),np.ones(1296,dtype=np.int64)])
H=np.concatenate([frame,np.eye(32,dtype=np.int64)[None]])
assert max(abs(U.ravel()))==1
def read(label):return list(csv.DictReader((out/(label+'.csv')).open()))
def fix(x):return round(F(x)*den)
def clean(key,f,T):
    if key=='early':
        a=f.reshape(18,18,2,2)
        assert np.max(abs(a))<den
        δ=int(abs(a[:,:,:,1]-a[:,:,:,0]).sum()+abs(a[:,:,:,0].sum(axis=1)).sum())
        return F(δ,den),0
    # trace in the real embedding is twice the complex trace
    m=(U.T@f)*8
    if T is None:
        assert key=='axes';shift=0
    else:
        A,B=T
        t=np.block([[A,-B],[B,A]])
        assert 512*max(map(abs,t.ravel().tolist()))<2**62
        shift=1
        while not strict(t+np.eye(32,dtype=np.int64)*shift):
            shift*=10
            assert shift<=10**6
        d=np.einsum('ijk,jk->i',H,t)
        if key=='ppt':d[:-1]*=sgn
        else:assert key=='psd'
        # Trace-one argument absorbs an identity correction of shift / den.
        m+=d
    return F(sum(map(abs,m.tolist()))+32*shift,32*den),shift
def run():
    rng=np.random.default_rng(170410)
    vec={};pos={};rows=[]
    for r in read('directions'):
        f=vec.setdefault((r['time'],r['hypothesis']),np.zeros(1296,dtype=np.int64))
        f[int(r['index'])]=fix(r['weight'])
    for r in read('effects'):
        A,B=pos.setdefault((r['time'],r['hypothesis']),np.zeros((2,16,16),dtype=np.int64))
        i,j=int(r['i']),int(r['j'])
        A[i,j]=A[j,i]=fix(r['real'])
        B[i,j]=fix(r['imag']);B[j,i]=-B[i,j]
        assert i!=j or B[i,j]==0
    summary=read('test_summary')
    for k,tag in enumerate(names):
        n=int(N[k]//2)
        u=raw[k].reshape(-1,4)
        a=np.array([rng.multivariate_hypergeometric(x,n,method='marginals')for x in u])
        for r in summary:
            if r['time']!=tag:continue
            test=(u-a if int(r['fold'])==0 else a).ravel()
            key=r['hypothesis']
            j=tag,key
            f=vec[j]
            assert np.max(abs(f))<den
            slack,shift=clean(key,f,pos.get(j))
            B=arb(slack.numerator)/slack.denominator
            ell=sum(int(s)*(arb(int(t)+den)/den).log()for s,t in zip(test,f))-n*B
            cut=arb(2000*20*6).log()
            assert ell>cut or ell<cut
            osc=int(np.ptp(f.reshape(324,4),axis=1).sum())
            rad=(ell-cut)*den/(n*osc)
            assert rad>0 or rad<0
            low=float(ell)-1.e-8
            assert ell>low and ell<float(ell)+1e-8 and abs(low-float(r['logE']))<.05
            L=max(0,float(rad)-1.e-11)
            assert L==0 or rad>L
            rows.append([tag,key,str(slack),shift,format(low,'.12f'),format(float(ell)+1e-8,'.12f'),ell>cut,format(L,'.14f')])
    assert len(rows)==40
    for kind in ['early','axes','psd','ppt']:
        v=[t for t in rows if t[1]==kind]
        print(kind,sum(t[6]for t in v),np.round([100*float(t[7])for t in v],5))
    write('certified_tests','time claim allowance identity_shift logE_lo logE_hi reject6 radius6',rows)
if __name__=='__main__':run()
