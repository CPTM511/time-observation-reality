"""Audit what quantity the supplied plot curves actually encode."""
from protocol import *
from scipy.optimize import least_squares
from scipy.special import roots_legendre
nodes,weights=roots_legendre(32)
def G(x,k,g):
    a,_=arc(x,k)
    return 2*(x+(k-1)*x**3*(1-.5*x))/g+np.log(a)
def sym(t,k,g,e,step):
    s=np.maximum(t,0.)/2.5
    w=np.minimum(1.,s);m=w[:,None]*(nodes[None,:]+1)/2
    I=G(w,k,g);R=G(m,k,g)
    sig=np.zeros(len(t))
    for v in (1-e,1+e):
        q=np.exp(-v*I)*(1.+v*w/g*(np.exp(v*R)@weights))
        q=1/k+(q-1/k)*np.exp(-2*v*k*(s-w)/g)
        before=1-(1-1/k)*np.exp(-2*v*np.maximum(t-step,0.)/(g*2.5))
        sig+=np.where(t>=0.,q,before)/2
    return sig
def scaled(v,k,a):
    return (np.array(v)**a-k**(-a))/(1-k**(-a))
def stats(u):
    return [np.sqrt(np.mean(u*u)),np.max(abs(u))]
def theory():
    base=[];sh=[]
    for n,j,ds in [(2,3,.7),(2,5,5.),(8,2,.7),(8,5,.83),(8,8,5.),(6,3,.8),(6,5,.8)]:
        t,Y=curve(n,j)
        k,g,step=(2.3,18.9,-150.) if n!=6 else (1.4,4.19,-100.)
        h=1/(2+ds);ep=h*(1.5-h*h)
        pair=(n,j)==(6,5)
        def model(p,a):
            k,g,e=p
            v=sym(t,k,g,e,step)
            if pair:
                # At the prior step the two variance offsets are opposite;
                # the scalar decay of V1 is independent of coupling.
                v[t<0]=1-(1-1/k)*np.exp(-2*np.maximum(t[t<0]-step,0.)/(g*2.5))
                v[t>=0]=1/arc(np.clip(t[t>=0]/2.5,0.,1.),k)[0]
            return scaled(v,k,a)
        I=(t>=0.)&(t<=70.)
        ids=(t<0.)&(t>step+.01)
        for e in (round(ep,2),ep):
            p=[k,g,e]
            for a in [.5,1.]:
                er=model(p,a)-Y
                base.append([n,j,ds,k,g,e,a,I.sum(),*stats(er[I]),*stats(er[ids]),step])
            if e==ep:
                # Cross-check analytic solution against a separate ODE solver
                sub=covariance(k,g,eps=e,mode='corrected'if pair else 'symmetric',until=28.)
                v=(model(p,1.)*(1-1/k)+1/k)[I]
                assert abs(v-sub(t[I]/2.5)[0]).max()<5.e-9
        # Descriptive parameters of published theoretical plot, not refitting data.
        for a in [.5,1.]:
            def err(v):
                p=[v[0],g,ep]if pair else v
                return (model(p,a)-Y)[I]
            opt=least_squares(err,[k]if pair else [k,g,ep],bounds=([1.01],[5.])if pair else ([1.01,1.,.01],[5.,50.,.99]),
                  gtol=1e-13,xtol=1e-14,ftol=1e-14)
            vals=[opt.x[0],None,None]if pair else opt.x
            sh.append([n,j,a,*vals,*stats(err(opt.x))])
            if a==.5:print(n,j,np.round(opt.x,6),stats(err(opt.x))[-1])
    save('figure_laws','figure index dist kf gamma eps exponent count rms max_abs prior_rms prior_max onset',base)
    save('inversion','figure index exponent shape rate coupling rms max_abs',sh)
def transfer():
    fits=[];summary=[];windows=[]
    for nm,j in [('indep',4),('sym3',2)]:
        name=next(k for k in files if k.startswith(nm)and 'result' in k)
        h=loadmat(file(name),squeeze_me=True)
        t=h['DT']*1000
        tt,y=curve(6,j)
        assert len(t)==len(tt)==10001
        n=h['ntot']
        v=h['sig2_norm']
        assert abs(h['err_sig2_norm']-np.sqrt(2*v/n)).max()<2.e-15
        k=h['sig2_tem']/h['sig2']
        assert max(abs(k-n))<1.e-7
        drift=h['sig2_drift'];raw=h['sig2']
        ref=np.mean(raw[2999:4900])
        win=np.mean(raw[5999:8000])
        def alt(z):return np.mean(z[(t>=-40)&(t<-5)])/np.mean(z[(t>=20)&(t<55)])
        summary.append([nm,n,np.mean(tt-t),np.std(tt-t),np.mean(raw/v),ref,win,alt(raw),alt(drift),
                      np.mean(v[2999:4900]),np.mean(v[5999:8000])])
        for signal in ('sig2_norm','sig2_drift'):
            for power in [1,.5]:
                x=h[signal]**power
                A=np.c_[x,np.ones(len(x))]
                o,b=np.linalg.lstsq(A,y,rcond=None)[0]
                x1=np.diff(x);y1=np.diff(y)
                cors=np.fft.ifft(np.fft.fft(x1)*np.conj(np.fft.fft(y1))).real/np.linalg.norm(x1)/np.linalg.norm(y1)
                l=int(cors.argmax());l-=10000*(l>5000)
                fits.append([nm,signal,power,o,b,*stats(o*x+b-y),l,cors[l],((1-b)/(-b))**(1/power)])
                if power==.5:print(nm,signal,fits[-1][3:])
        for a,b in [(-40,-5),(-5,-1),(0,1),(1,2),(2,3),(2.25,2.75),(3,4),(4,6),(6,10),(10,20),(20,55),(55,85)]:
            w=(t>=a-1e-8)&(t<b-1e-8);q=(tt>=a-1e-8)&(tt<b-1e-8)
            windows.append([nm,a,b,w.sum(),v[w].mean(),drift[w].mean(),y[q].mean(),y[q].std()])
    print('platforms',[(u[0],u[1],*np.round(u[-4:],4))for u in summary])
    save('mapping','protocol quantity power slope intercept rms max_abs lag cosine ratio',fits)
    save('summary','protocol trials shift jitter scale demo_window after_window raw_ratio drift_ratio demo_mean post_mean',summary)
    save('windows','protocol start end points raw drift figure_mean figure_sd',windows)
def repeat():
    rows=[]
    for j,l in [(2,1),(3,2),(4,7)]:
        a,b=curve(2,j);u,v=curve(8,l)
        rows.append([j,l,len(a),np.mean(u-a),np.max(abs(u-a-np.mean(u-a))),*stats(b-v),int(np.array_equal(b,v))])
    save('reused','fig2 fig8 n shift dev rms max_abs identical',rows)
if __name__=='__main__':theory();transfer();repeat()
