"""Alternative integration, phase derivative by solving the two end source
linear systems independently, finite wave time checks and cross-model tests."""
from pathlib import Path
from itertools import combinations
import csv
import numpy as np
from scipy.linalg import solve_banded
from scattering import require,cov,tdelay,outline,flat_fourier
from microscopic import OUT,write,cutpoints,case
def read(name):
    with (OUT/(name+'.tsv')).open(encoding='utf-8')as fp:return list(csv.DictReader(fp,delimiter='\t'))
def phase_columns(m,d,E):
    start,t=outline(m,d)
    N=len(t)+1
    A=np.zeros((3,N),complex)
    A[1,:]=E
    A[1,[0,-1]]=(E+1j*np.sqrt(1-E*E))/2
    A[0,1:]=t;A[2,:-1]=t
    b=np.zeros((N,2),complex)
    b[0,0]=b[-1,1]=1.
    return solve_banded((1,1),A,b)
def derivative(m,p):
    def diff(u):
        a=phase_columns(m,p,u)
        b=phase_columns(m,p,-u)
        v=np.angle(a/b)/(2*u)
        step=np.diff(v[:,0]-v[:,1])
        return step
    h=1e-4/m
    w=(4*diff(h/2)-diff(h))/3
    _,s=tdelay(m,p)
    return np.max(np.abs(w-s-s[::-1]))
def numerical():
    data=[]
    for m in (4,8,16,32,64):
        for p in (0.,.35,.55):
            ph=derivative(m,p)
            for k in (0.,.4,1.):
                a,f=cov(m,p,1.2,k*1.2)
                b,g=cov(m,p,1.2,k*1.2,factor=32,order=20)
                err=np.max(abs(a-b))
                fourier=(np.max(abs(a-flat_fourier(m,1.2,k*1.2,len(a),262144)))
                         if k>0 and p==0 else None)
                y=dict(m=m,delta=p,k=k,cov_err=err,phase_limit=ph,fft_err=fourier)
                require(err<2e-11 and ph<1e-6 and(not fourier or fourier<2e-10),y)
                data.append(y)
    write('alternative',data)
    print('integral, phases, Fourier',*[max(r[k]or 0 for r in data)for k in ('cov_err','phase_limit','fft_err')])
def gram():
    thermal={(int(r['m']),float(r['delta']),int(r['i']),int(r['j'])):r for r in read('two_site')
        if r['meshOrder']=='4' and r['hot']=='1.2'}
    groups=[]
    for m in (4,8,12,16,24,32,48,64):
        for i,j in combinations(range(6),2):
            for a,b in ((i,j),(j,i)):
                z=lambda p:thermal[m,p,a,b]
                key=lambda u,p:float(z(p)[u])
                hot=sum(key('g005',p)for p in (0.,.55))
                slope=sum(key('d1',p)-key('d0',p)for p in (0.,.55))
                estimate=abs(2*hot/slope)
                r0=key('radar',0.)
                r1=key('radar',.55)
                pred0=key('scale5',0.)
                pred1=key('scale5',.55)
                alpha=key('g005',0.)/hot
                require(abs(estimate-1/(alpha/pred0+(1-alpha)/pred1))<1e-9,'harmonic identity')
                groups.append(dict(m=m,i=a,j=b,reference1=r0,reference2=r1,prediction=estimate,
                    weight1=alpha,relative1=estimate/r0-1,relative2=estimate/r1-1,
                    nearest=min(abs(estimate/r0-1),abs(estimate/r1-1))))
    write('two_channels',groups)
    sel=[r for r in groups if r['m']==64]
    print('mix',max(sel,key=lambda r:r['nearest']))
    pulses=read('wave_times')
    base={(int(r['m']),float(r['delta']),float(r['width']),int(r['i']),int(r['j'])):r
        for r in pulses if r['dt']=='0.5' and r['extra']=='0'}
    test=[]
    for r in pulses:
        m,p,w,i,j=int(r['m']),float(r['delta']),float(r['width']),int(r['i']),int(r['j'])
        b=base[m,p,w,i,j]
        y=thermal[m,p,i,j]
        test.append(dict(m=m,delta=p,width=w,dt=r['dt'],extra=r['extra'],i=i,j=j,
             peak_repeat=float(r['peak'])/float(b['peak'])-1,mean_repeat=float(r['mean'])/float(b['mean'])-1,
             peak_error=float(y['scale5'])/float(r['peak'])-1,mean_error=float(y['scale5'])/float(r['mean'])-1,
             peak_known=float(y['known'])/float(r['peak'])-1,peak_warm=float(y['warm_pair'])/float(r['peak'])-1))
    write('pulse_comparison',test)
    print('repeats',max(abs(u['peak_repeat'])for u in test),max(abs(u['mean_repeat'])for u in test))
    comparison=[]
    for m in (4,8,12,16,24,32,48,64):
        for p in (0.,.35,.55):
            x=cutpoints(m)/m
            N=np.array([1-p*np.cos(np.pi*z/6)**6 for z in x])
            w=np.r_[0,np.cumsum(.5*np.diff(x)*(1/N[1:]+1/N[:-1]))]
            for a,b in [(i,j)for i in range(6)for j in range(6)if i!=j]:
                y=thermal[m,p,a,b]
                radar=float(y['radar'])
                grad=float(y['d1'])-float(y['d0'])
                g=float(y['g005'])
                extra=.002*np.sin(2.5*x[a])
                comparison.append(dict(m=m,delta=p,i=a,j=b,flat=2*abs(x[a]-x[b])/radar-1,
                    six_speeds=2*N[a]*abs(w[a]-w[b])/radar-1,
                    optical=float(y['radar_cont'])/radar-1,
                    scaled=float(y['scale5'])/radar-1,
                    poor_clock=float(y['scale5'])/(radar*N[a])-1,
                    drifted_endpoint=abs(2*g/(grad+extra))/radar-1))
    write('simple_controls',comparison)
    sel=[r for r in comparison if r['m']==64 and r['delta']==.35]
    print('controls',*[max(abs(r[t])for r in sel)for t in ('flat','six_speeds','optical','scaled','poor_clock','drifted_endpoint')])
if __name__=='__main__':
    numerical();gram()
