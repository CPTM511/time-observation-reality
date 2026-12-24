"""Public sample audit, Zenodo 4242922. Expects ESE_ORIGINAL=<folder>.
Use --check-only to inspect the validated subset without writing final tables.
See optical-trap-plan.md. Never execute code inside the archived MATLAB files."""
from protocol import *
from scipy.ndimage import uniform_filter1d
import re,sys
N=10000
t=np.arange(-5000,5001)/50
bands=[(-40.,-5.),(20.,55.)]
def plateau(y):
    return [float(y[(t>=a)&(t<=b)].mean())for a,b in bands]
def line(x):
    w=np.linspace(-1,1,len(x))
    return x-x.mean()-w*(x*w).sum()/(w*w).sum()
def diagnose(raw):
    v=raw[:,4].reshape(50,N).mean(axis=0)
    pos=v.argmax()
    V=np.roll(v,1000-pos)
    a=np.median(V[:760]);b=np.median(V[1220:1700])
    z=(V-a)/(b-a)
    def drive(start,end):
        up=825+np.flatnonzero(z[825:1000]>start)[0]
        down=1000+np.flatnonzero(z[1000:]<1+end)[0]
        return up,down
    h,g=drive(.01,.012);cut=(pos+h-1000)%N
    ret=np.argmin(np.diff(z))+1
    R=z[ret-25:ret+26]
    assert len(R)==51
    flat=(raw[:,4]-a)/(b-a)
    trig=np.flatnonzero(np.diff((flat>2).astype(int))>0)+1
    gap=np.diff(trig)
    durs=[(u,v,*drive(u,v))for u in [.01,.02,.05]for v in [.01,.012,.03]]
    pulse=[[u,w,(pos+p-1000)%N,(q-p)/50]for u,w,p,q in durs]
    # Two independent diagnostics of the protocol: the return transition
    # and the maximum normalized voltage in the window of the reverse drive.
    vals=[len(trig),gap.min(),np.median(gap),gap.max(),a,b,z.max(),
        cut,(g-h)/50,min(p[-1]for p in pulse),max(p[-1]for p in pulse),
        (ret-h)/50,float(z[ret-230:ret+60].max()),np.sum((R>.1)&(R<.9)),
        np.sum(raw[:,4]>7.3)]
    log=[[k/50,z[h+k],z[ret+k]]for k in range(-10,201)]
    return cut,vals,pulse,log
def read(name):
    mat=loadmat(file(name),squeeze_me=True)
    assert not [k for k in mat if k not in ['data','header']and not k.startswith('__')]
    h=str(mat['header'])
    assert re.search(r'Samples\s+500000\b',h)and re.search(r'Rate\s+50000\b',h)
    raw=mat['data'].reshape(-1,5)
    assert raw.shape==(500000,5)and np.all(np.isfinite(raw))
    cut,vals,th,log=diagnose(raw)
    a,b,c,d,v=raw.T;light=a+b+c+d
    assert np.min(abs(light))>0
    x=(a+b-c-d)/light;y=(a+d-b-c)/light
    intensity=light.reshape(50,N).mean(1)
    split=name.split('_');tag=[split[0],int(split[-1][:-4])]
    ls=[intensity.min(),intensity.max(),np.max(abs(np.diff(intensity))),
        np.argmax(abs(np.diff(intensity)))+1]
    control=[*tag,h.splitlines()[0],*vals,*ls]
    stats=[];traces=[];offset=[];blocks=[]
    for axis,channel in [('x',x),('y',y)]:
        detrend=line(channel)
        # 45 trials; patterns of an onset-selected repetition.
        def indices(first=2):
            return (np.arange(first,first+45)*N+cut)[:,None]+np.arange(-5000,5001)
        idx=indices()
        assert idx.min()>=0 and idx.max()<len(v)
        fixed=detrend[idx]
        series=channel.reshape(50,N).mean(1)
        offset.extend([*tag,axis,j+1,intensity[j],value]for j,value in enumerate(series))
        for mode,u in [('primary',fixed),('undetrended',channel[idx]),
                ('one_later',detrend[indices(3)]),
                ('minus_40ms_mean',(channel-uniform_filter1d(channel,2001,mode='nearest'))[idx]),
                ('pointwise_MAD',fixed)]:
            if mode=='pointwise_MAD':
                var=(np.median(abs(u-np.median(u,axis=0)),axis=0)/.6744897501960817)**2
            else:var=u.var(axis=0,ddof=1)
            pre,post=plateau(var)
            stats.append([*tag,axis,mode,pre,post,pre/post,
                          var[2999:4900].mean(),var[2999:4900].mean()/post])
            if mode=='primary':
                traces.extend([*tag,axis,k,k+2,var[(t>=k)&(t<k+2)].mean()]
                    for k in range(-60,60,2))
        for k in range(5):
            # leave out an entire contiguous block of nine cycles
            rem=np.arange(45)//9!=k
            pre,post=plateau(fixed[rem].var(axis=0,ddof=1))
            blocks.append([*tag,axis,3+9*k,11+9*k,pre,post,pre/post])
    return [control],stats,traces,offset,blocks,[[*tag,*j]for j in th],[[*tag,*j]for j in log]
def main():
    results=[[]for _ in range(7)]
    brief='--check-only'in sys.argv
    for name in list(files)[:10]:
        if brief:
            try:file(name)
            except AssertionError:print('not yet verified:',name);continue
        rows=read(name)
        print(name,round(rows[0][0][11],3),*[round(p[6],3)for p in rows[1]if p[3]=='primary'])
        for x,z in zip(results,rows):x.extend(z)
    if brief:return
    assert len(results[0])==10
    names=['drive','raw_plateau','raw_trace','cycle_drift','leave_block','trigger','drive_sample']
    keys=['date n gap_lo gap_med gap_hi low high peak onset duration_ms dur_min dur_max reset_ms reset_max return_middle script_hits light_min light_max biggest_jump after_cycle',
          'axis method pre post ratio demo demo_over_post','axis start_ms stop_ms variance',
          'axis cycle light raw_mean','axis omit_start omit_stop pre post ratio',
          'start_threshold stop_threshold onset duration_ms','delay_ms onset reset']
    for outname,label,rows in zip(names,keys,results):save(outname,'family file '+label,rows)
if __name__=='__main__':main()
