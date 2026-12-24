"""A path flag and a reversible clock. Optimise k binary marker measurements 
for a fixed root fidelity f in (0,1). No data used here."""
from pair_screen import save
from math import sqrt,atan,atan2,cos,sin,asin,acos,pi,hypot
from scipy.optimize import brentq
from scipy.special import ellipe,ellipk
import numpy as np
def arc(f):
    return ellipe(f*f)-(1-f*f)*ellipk(f*f)
def chord(f,x,y):
    return 2*sin((y-x)/2)*sqrt(max(0.,f*f-sin((x+y)/2)**2))
def parameter(f,x,y):
    g=f*f-sin((x+y)/2)**2
    return sin((y-x)/2)/sqrt(g) if g>0 else 0.
def advance(f,x,w):
    # Largest y satisfying the invariant chord condition.
    s,c=sin(x),cos(x)
    A=1+w*w*(c*c-f*f);B=max(0.,f*f-s*s)
    H=hypot(w*s*c,sqrt(A*B))
    d=w*(H-w*s*c)/A if s<=0 else w*B/(H+w*s*c)
    return x+2*atan(d)
def best(f,k):
    # No reflection promise. k=1 has no witness gap and no unique design.
    assert 0<f<1 and k>0
    if k==1:return f,np.array([0.]),None
    r=asin(f)
    if k==2:return f*f,np.array([-r,r]),1.
    def path(w):
        V=[asin(f*w) if k%2==0 else 0.]
        while len(V)<(k-1)//2:
            if V[-1]>=r:return V
            V.append(advance(f,V[-1],w))
        return V
    def res(w):
        x=path(w)[-1]
        return (parameter(f,x,r)if x<r else 0.)-w
    w=brentq(res,0,1,xtol=5e-16,rtol=1e-15)
    T=path(w)+[r]
    U=[-v for v in T[::-1] if v]+T
    assert len(U)==k and min(np.diff(U))>0
    check=max(abs(parameter(f,x,y)-w)for x,y in zip(U,U[1:]))
    assert check<1.e-8,(check,f,k)
    return .5*sum(chord(f,x,y)for x,y in zip(U,U[1:])),np.array(U),w
def binary(f,phi):
    # P and Q are pure states (opposite transverse components, common z).
    D=sqrt(1-f*f)
    x=D*np.cos(phi);y=1-f*np.sin(phi)
    return np.clip(.5*(y+x),0.,1.),np.clip(.5*(y-x),0.,1.)
def hidden(f,angles):
    U=np.sort(angles)
    return .5*(2*f+sin(U[0])-sin(U[-1])+sum(chord(f,x,y)for x,y in zip(U,U[1:])))
def upper(p,q,mirror=False,full=False):
    # each input is an array of conditional binary first-output probabilities
    p=np.atleast_1d(p);q=np.atleast_1d(q)
    a,d=p+q,p-q
    if mirror:a,d=np.r_[a,2-a],np.r_[d,d]
    a=np.where(d>=0,a,2-a);d=abs(d)
    lines=sorted(zip(np.r_[d,0.,0.],np.r_[-a,-2.,0.]),key=lambda w:(w[1],-w[0]))
    H=[]
    for b,m in lines:
        if H and m<=H[-1][2]+5e-14:
            assert b<H[-1][1]+1.e-9
            continue
        while H:
            x,c,n=H[-1]
            w=(c-b)/(m-n)
            if w>x+1e-14:break
            H.pop()
        H.append((w if H else -np.inf,b,m))
    z=np.array([x for x,b,m in H[1:]])
    weight=.5*np.diff([m for x,b,m in H])
    assert abs(sum(weight)-1)<1.e-9 and abs(z@weight)<1.e-9
    assert min(z)>-1.-1.e-10 and max(z)<1.+1.e-10
    S=1.-z*z;S[abs(S)<1.e-14]=0.
    score=np.sqrt(np.maximum(S,0))@weight
    if full:return score,z,weight
    return score
def run():
    rows=[];angles=[];asym=[]
    target=brentq(lambda f:f*ellipk(f*f)-1,.1,.99)
    print('continuous optimum',target,arc(target),target-arc(target))
    for f in [.1,.25,.5,target,1/sqrt(2),.8,.9,.99]:
        K=ellipk(f*f)
        coeff=f*f*(1-f*f)*K**3/6
        prev=1
        for k in [1,2,3,4,5,6,7,8,12,16,32,64,128,256,1024]:
            s,U,w=best(f,k)
            p,q=binary(f,U)
            e=abs(upper(p,q)-s)
            if k%2==0:
                e=max(e,abs(upper(p[k//2:],q[k//2:],True)-s))
            assert e<1e-7 and s>=arc(f)-1.e-10 and s<=prev+1.e-10,(k,f,e)
            assert max(abs(np.sqrt(p*q)+np.sqrt((1-p)*(1-q))-f))<1.e-7
            prev=s
            if k<=12:
                for j,(phi,a,b)in enumerate(zip(U,p,q)):
                    angles.append([f,k,j,phi,cos(phi),-sin(phi),a,b])
            rows.append([f,k,s,f-s,arc(f),s-arc(f),e])
            if k>1:asym.append([f,k,w,(k-1)*w/K,coeff,(s-arc(f))*(k-1)**2/coeff])
            if f==.5 and k<=6:print(k,s,f-s,'phi',np.round(U,5))
    print('error and asymptotic',max(r[-1]for r in rows),[round(a[-1],7)for a in asym if a[1]==1024])
    save('optimal','f settings classical gap unlimited excess residual',rows)
    save('angles','f settings j phi tangent_axis z p q',angles)
    save('limit','f settings invariant normalized coefficient ratio',asym)
if __name__=='__main__':run()
