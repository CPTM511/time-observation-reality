"""Rebuild the April 22 source tables and Talbot coefficients. Lengths in SI except as marked.
Raw ZIP read in memory. This module never imports the archived Python files.
"""
import hashlib,io,zipfile,re
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy import special as sp, constants as const
from numpy import pi
from openpyxl import load_workbook
d=133.e-9
L=.98375
density=971.
mm=const.atomic_mass*1000
hbarc=const.hbar*const.c
nm=1e-9
PW=(560.,540.,575.)
TW=(620.,575.,575.)
BRANCH=dict(alpha=4.5,waist=TW,cross="text")
def raw():
    packet=Path('na.zip').read_bytes()
    assert hashlib.md5(packet).hexdigest()=='7917961b27676f4e9df3af6d3b01c374'
    with zipfile.ZipFile(io.BytesIO(packet)) as z:
        assert z.testzip() is None
        names=z.namelist()
        def data(s):
            hit=[k for k in names if k.endswith("/22042025/"+s)]
            assert len(hit)==1, (hit,s)
            return io.BytesIO(z.read(hit[0]))
        wb=load_workbook(data('Powerscan_85kTh_22042025.xlsx'),read_only=True,data_only=False)
        head,*rows=wb.active.values
        assert head==('name','Full counts (kcounts/s)','integration time (s)','# scan steps','step size (nm)','G1 laser power (mW)','G2 laser power (mW)','G3 laser power (mW)','Comments')
        assert len(rows)==95==sum('Interference Scans' in f and f.endswith('.dat') for f in names)
        scans=[]
        for k,r in enumerate(rows,1):
            assert r[0]==f'Sodium_int_powerscan_{k}' and r[2:5]==(1,41,15) and r[8] is None
            stream=data('Interference Scans/'+r[0]+'_s1.dat')
            assert re.fullmatch(rb'[-0-9\t\r\n ]+',stream.getvalue()) is not None
            a=np.loadtxt(stream,dtype=int)
            assert a.shape==(41,2)
            scans.append(a)
        power=np.array([r[5:8] for r in rows])
        full=np.array([r[1] for r in rows])*1000
        assert np.min(power[:,0])>=1
        pos,cnt=np.stack(scans).transpose(2,0,1)
        assert np.min(cnt)>0 and (cnt<=full[:,None]).all()
        mass=np.loadtxt(data('Mass spec/Sodium_He_60sccm_Ar_161sccm_356C_425nm_L12p5cm_HP_massscan_16.dat'))
        assert np.min(mass[:,1])>=0 and np.all(np.diff(mass[:,0])==5000)
    return pos,cnt,full,power,mass
x,y,full,powers,spec=raw()
powerset,idx=np.unique(powers,axis=0,return_inverse=True)
n=y.sum(axis=1)
angles=2*pi*x/133.
design=np.stack((np.cos(angles),-np.sin(angles)),axis=-1)
index=np.arange(len(n))
odd=index[index%2==0]
even=index[index%2==1]
def masslaw(inter=10,window=.15,mode='script'):
    m,w=spec.T.copy()
    m*=.002
    if mode=='script':
        if inter!=1:
            g=np.linspace(m[0],m[-1],inter*len(m))
            w,m=np.interp(g,m,w),g
        a=np.abs(m-170.) < 170.*window
        m,w=m[a],w[a]
    elif mode=='integral':
        a,b=170.*(1.+np.array([-1,1])*window)
        edges=np.r_[a,m[(m>a)&(m<b)],b]
        t,g=sp.roots_legendre(inter)
        mi,ma=edges[:-1,None],edges[1:,None]
        grid=.5*(mi+ma+(ma-mi)*t)
        w=(np.interp(grid,m,w)*g*(ma-mi)).ravel()
        m=grid.ravel()
    else: raise KeyError(mode)
    return m,w/w.sum()
def trweights(grid):
    d2=np.diff(grid)/2
    return np.r_[d2,0]+np.r_[0,d2]
def speedlaw(mean=158.,sd=9.,nv=39,mode='script'):
    if mode=='script':
        t=sp.ndtri(np.arange(1,nv+1)/(nv+1))
        t=np.sort(np.r_[t,[-2.5,-2.,-1.5,1.5,2.,2.5]])
        w=trweights(t)
    elif mode=='integral':
        t,w=sp.roots_legendre(nv)
        t*=7.
    else:raise KeyError(mode)
    w=w*np.exp(-t*t/2)
    assert (mean+sd*t).min()>0
    return mean+sd*t,w/w.sum()
def grid(inter=10,window=.15,mean=158.,sd=9.,nv=39,mode='script',mono=False):
    m,p=masslaw(inter,window,mode)
    v,q=speedlaw(mean,sd,nv,mode)
    if mono: return np.array([m@p]),np.array([mean]),np.ones(1)
    return np.repeat(m,len(v)),np.tile(v,len(m)),np.outer(p,q).ravel()
def section(m,cross):
    if cross=='script': return (0.5837*m**(2/3)-1.5)*4.24e-20
    elif cross=='text': return (.537*m-1.5)*1.e-20
    raise KeyError(cross)
def optics(m,v,power=powerset,alpha=4.45,waist=PW,cross='script',level=1.,abslevel=1.):
    p=np.asanyarray(power)*1.e-3*level
    fluence=(p/(np.array(waist)*1.e-6)).T[:,:,None]/v
    photons=16*d*section(m,cross)*abslevel/(np.sqrt(2*pi)*const.h*const.c)*fluence
    dipole=8*np.sqrt(2*pi)*(-alpha*1.e-30*m*1000/22.9897)/hbarc*fluence[1]
    return photons,dipole
def xi0(m,v):return const.h*L/(m*mm*v*d*d)
def params(ell,m,v,classical=False,**opts):
    (f,g,h),phi=optics(m,v,**opts)
    arg=pi*ell*xi0(m,v)
    if classical:return f,g,h,phi*arg,.5*g
    return f,g,h,phi*np.sin(arg),.5*g*np.cos(arg)
def middle(ell,g,u,z):
    # Analytic continuation through u+z=0 and u-z=0. Use real Bessel for large oscillatory arguments.
    order=2*ell
    a=(u-z)*.5
    b=-(u+z)*.5
    t=a*b
    out=np.empty_like(t)
    reg=t>=-.1
    out[reg]=np.exp(-.5*g[reg])*a[reg]**order/sp.factorial(order)*sp.hyp0f1(order+1,t[reg])
    if (~reg).any():
        out[~reg]=np.exp(-.5*g[~reg])*(-a[~reg]/b[~reg])**ell*sp.jv(order,2*np.sqrt(-t[~reg]))
    return out
def signal(ell,m,v,classical=False,**opts):
    f,g,h,u,z=params(ell,m,v,classical,**opts)
    b=sp.ive(ell,.5*f)*sp.ive(ell,.5*h)
    if ell==0:return b*sp.i0e(.5*g)
    return b*middle(ell,g,u,z)
def massradius(m):return (3*m*mm/(4*pi*density))**(1/3)
def clock(ell,m,v,length=10.,nz=200,zmax=8.,point=False):
    """Damping exponent in 10^15 s, length in nm. Eq. (10)."""
    if not ell:return m*0
    radius=massradius(m)/(length*nm)
    A=ell*d*xi0(m,v)/(length*nm)
    sat=2*L/v*(m*mm/const.m_e)**2/1e15
    if point:
        return sat*(1-np.sqrt(pi/2)*sp.erf(A/np.sqrt(2))/A)
    z=np.linspace(1.e-10,zmax,nz)
    w=trweights(z)*np.exp(-z*z*.5)
    out=np.empty_like(m)
    for start in range(0,len(m),1200):
        s=slice(start,start+1200)
        r=radius[s,None]
        az=A[s,None]*z
        f=1-sp.sici(az)[0]/az
        out[s]=9*np.sqrt(2/pi)*((sp.spherical_jn(1,z*r)/r)**2*f)@w
    return sat*out
def table(E=1,classical=False,law=None,**opts):
    m,v,w=grid() if law is None else law
    return np.array([signal(ell,m,v,classical=classical,**opts)@w for ell in range(E+1)])
def coeff(t):return 2*t[1:]/t[:1]
def transmission_vis(classical=False,law=None,**opts):
    a,b=table(1,classical,law,**opts)
    return a[idx],2*b[idx]/a[idx]
def rate_table(taus,length=10.,ell=1,law=None,nz=200,zmax=8.,point=False,**opts):
    m,v,w=grid() if law is None else law
    norm=signal(0,m,v,**opts)@w
    base=signal(ell,m,v,**opts)*w
    A=clock(ell,m,v,length,nz,zmax,point)
    decay=np.exp(-A[:,None]/np.atleast_1d(taus)[None,:])
    return norm,2*(base@decay)/norm[:,None]
def serial(obj):
    if isinstance(obj,np.ndarray):return obj.tolist()
    if isinstance(obj,np.generic):return obj.item()
    raise TypeError(repr(obj))
def emit(value):
    import json
    print(json.dumps(value,default=serial,allow_nan=False,ensure_ascii=False,indent=1))
def summary(v):
    return dict(min=np.min(v),mean=np.mean(v),median=np.median(v),max=np.max(v))
def mean_std(m,w):return [w@m,np.sqrt(w@(m-m@w)**2)]
if __name__=="__main__":
    t=table(6)
    a=coeff(t)
    c=coeff(table(6,True))
    ta=table(6,False,None,**BRANCH)
    ar=coeff(ta)
    cr=coeff(table(6,True,None,**BRANCH))
    result=dict(sha=hashlib.sha256(Path("na.zip").read_bytes()).hexdigest(),scans=len(n),groups=len(powerset),steps=y.size,counts=y.sum(),per_step=summary(y),per_scan=summary(n),shift=summary(x),deltax=summary(np.diff(x)),G2zero=index[powers[:,1]==0]+1,reference=summary(full),mass=spec,law={})
    for tag,kwargs in [('script',{}),('raw',dict(inter=1)),('full',dict(mode='integral'))]:
        m,v,w=grid(**kwargs)
        result["law"][tag]=dict(nodes=len(m),nodesm=len(np.unique(m)),m=mean_std(m,w),v=mean_std(v,w),min=m.min(),max=m.max(),rad=mean_std(massradius(m)/nm,w),ratio=mean_std(xi0(m,v),w),A=mean_std(clock(1,m,v),w))
    result.update(powers=powerset,idx=idx,ranges={k:[summary(g) for g in r] for k,r in zip(['Q','Cl','textQ','textCl'],[a,c,ar,cr])},T=t[0],Ttext=ta[0],Q=a,Cl=c,textQ=ar,textCl=cr)
    emit(result)
