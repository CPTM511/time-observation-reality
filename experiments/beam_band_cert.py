"""Independent verification of averaged roots, positivity and near-edge constants."""
from beam_limit_cert import *
def coeff(m,c,l,r):
    y=(c+m*r**3).rsqrt();q=m*y*y
    d=q*(r**3-l**3);beta=q*r**3
    assert d>0 and d<A('.70')
    # positive terms in a binomial expansion. k=0,1 and powers p=1,3,5.
    ans={}
    for k in [0,1]:
        p=(r**(k+1)-l**(k+1))/(k+1);factor=b=A(1)
        terms=[p,p,p]
        for i in range(1,180):
            factor=factor*(2*i-1)/(2*i);b*=d
            p=(3*i*beta*p-l**(k+1)*b)/(3*i+k+1)
            e=p*factor
            terms[0]+=e;terms[1]+=(2*i+1)*e;terms[2]+=(2*i+1)*(2*i+3)*e/3
        # ceil tail at 180 by geometric series with ratios <=0.72
        tail=(r-l)*r**k*d**180*363**2/A('.28')
        for u,e in zip([1,3,5],terms):ans[k,u]=(e+arb(0,tail))*y**u
    return ans
def integral(m,c,z,w):
    x=w
    out=[[],[],[]]
    last=A(1)
    p=[1,3,5]
    sums=[A(0),A(0),A(0)]
    pieces=[]
    for t in z:
        l=t*(1-x);r=t*(1+x)
        gap=coeff(m,c,last,l)
        band=coeff(m,c,l,r)
        pieces.append((gap,band))
        for i,j in enumerate(p):
            sums[i]+=gap[0,j]
            out[i].extend([sums[i]+(r*band[0,j]-band[1,j])/(2*x*t),band[0,j]/(2*x*t)])
            sums[i]+=band[0,j]
        last=r
    v=out[0];dc=[-a/2 for a in out[1]]
    dm=[-(a-c*b)/(2*m)for a,b in zip(v,out[1])]
    mixed=[3*(a-c*b)/(4*m)for a,b in zip(out[1],out[2])]
    return v,dc,dm,pieces,mixed
def trial(m,c,z,w,obs,V):
    v,d,e,pcs,mix=integral(m,c,z,w)
    diff=[p-q for p,q in zip(v,obs)]
    h=inv(diff,V)
    return mulsum(diff,h)-rlo.union(rhi)**2,mulsum(d,h),mulsum(e,h),v,h,pcs,mulsum(d,inv(e,V))+mulsum(mix,h)
def Jpart(m,c,l,r,F,A0,A1,sign,N=1500):
    """Monotonic rectangles with exact affine weight integrals, reset cumulative weight at each boundary."""
    assert l<r and F>0 and sign!=0
    d=(r-l)/N
    z=l;H=F;W=A(0)
    minS=A(1e5)
    for i in range(N):
        b=z+d
        y2=(1/(c+m*z**3)).union(1/(c+m*b**3))
        avg=A0+A1*(z+b)/2
        assert sign*avg>0
        G=H+d*avg*(y2*y2.sqrt())
        assert G>0
        W+=d*y2/(z.union(b)*H.union(G))
        minS=minS.min(H.union(G)/y2)
        z=b;H=G
    return W,minS
def verify(t,N=1500):
    u,y,V=data(t)
    z=[1+A(x)for x in t['z']]; w=A(t['half'])
    dm=A('2.e-13');dc=A('1.2e-11')
    m0,c0=(A(i)/1000000 for i in t['point'])
    m=m0+arb(0,dm); c=c0+arb(0,dc)
    f,p,a,v,h,pcs,mix=trial(m,c,z,w,y,V)
    assert a>0
    tests=[]
    for k in [-1,1]:

        F=trial(m0+k*dm,c0,z,w,y,V)[0]+arb(0,2*abs(p)*dc)
        G=trial(m0,c0+k*dc,z,w,y,V)[1]+arb(0,abs(mix)*dm)
        assert k*F>0 and k*G>0,(w,F,G)
        tests.append([str(F),str(G)])
    B=m*m*a
    g0=sum(h[::2])/(m+c).sqrt()
    gT=-h[-1]*(1+w)/(2*w*(m*(z[-1]*(1+w))**3+c).sqrt())
    assert min(g0,gT)>0
    last=A(1);S=A(0);J=A(0)
    rows=[];minimum=A('1e7')
    for i,j in enumerate(z):
        l=j*(1-w);r=j*(1+w);delta=2*w*j
        gap,band=pcs[i]
        p=sum(h[2*i::2])
        sg=1 if p>0 else -1
        if i:
            V0,U=Jpart(m,c,last,l,S,p,A(0),sg,N)
            J+=V0;minimum=minimum.min(U)
        S+=p*gap[0,3]
        assert S>0
        q=sum(h[2*i+2::2])+h[2*i+1]/delta
        k0=q+h[2*i]*r/delta;k1=-h[2*i]/delta
        sg=1 if k0+k1*l>0 else -1
        assert sg*(k0+k1*r)>0
        if i<len(z)-1:
            start=j if i==0 else l
            base=S
            if i==0:
                tail=coeff(m,c,l,j)
                base=S+k0*tail[0,3]+k1*tail[1,3]
            V0,U=Jpart(m,c,start,r,base,k0,k1,sg,N)
        else:V0,U=Jpart(m,c,l,j,S,k0,k1,sg,N)
        J+=V0;minimum=minimum.min(U)
        left=S
        S+=k0*band[0,3]+k1*band[1,3]
        if i<len(z)-1:assert S>0
        else:assert S.contains(0) and sg<0
        rows.append([str(left),str(S)])
        last=r
    P=((g0+B/m)**2/g0+gT)/4
    return dict(w=str(w),mu=str(m*1000000),C=str(c*1000000),J=str(J),B=str(B),g0=str(g0),
                gT=str(gT),P=str(P),constant=str((P*J).sqrt()),lip=str((P*J/2).sqrt()),
                slope_mu=str(m*m*P*1000000/B),min_s=str(minimum.lower()),weights=rows,signs=tests)
def point():
    t=json.loads((ROOT/'beam_limit.json').read_text(),parse_float=str)
    m,c,z,u,y,V,v,h,edges=enclose(t)
    inc=A(0);sides=[];a=[];caps=[]
    P=G=Y=A(0)
    last=A(1);g=sum(h[::2])
    for i,j in enumerate(z):
        vb=v[2*i+1]
        J,p=backwards(m/1000000,vb,last,j,184)
        inc+=g*p*vb**3
        left=inc/vb**2
        ai=abs(h[2*i+1])*vb
        inc+=h[2*i+1]*vb**3
        right=inc/vb**2
        if i<len(z)-1:assert right>0
        else:assert right.contains(0)
        g-=h[2*i]
        d=3*m*j**3*vb**2/2000000
        cap=(3-2*d).sqrt()
        a.append(ai);caps.append(cap);sides.append([left,right])
        P+=ai*cap
        G+=2*ai*(ai/(left+right)).sqrt()/3
        Y+=ai*(3-d).sqrt()
        last=j
    # Nondegenerate Jacobian: norm squared derivative in m; derivative of C stationarity residual in C.
    m/=1000000;c/=1000000
    dc=[];dd=[];H=L=A(0);p2=[]
    last=A(1)
    for j in z:
        F=coeff(m,c,last,j)
        J=(c+m*j**3).rsqrt()
        H+=F[0,3];L+=F[0,5]
        dc.extend([-H/2,-J**3/2]);dd.extend([3*L/4,3*J**5/4])
        d=3*m*j**3*J**2/2
        p2.extend([-j*J*d/6,J*(-2*d+3*d*d)/6])
        last=j
    fcc=mulsum(dc,inv(dc,V))+mulsum(dd,h)
    assert fcc>0
    r=json.loads((ROOT/'beam_limit_cert.json').read_text())
    J=A(r['J']);B=A(r['B'])
    change=-mulsum(h,p2)*m**2/B
    return dict(a=list(map(str,a)),caps=list(map(str,caps)),sides=[list(map(str,k))for k in sides],
                mu2=str(change*1000000),fcc=str(fcc),P=str(P),G=str(G),Kp=str((J*P).sqrt()),
                Kg=str((J*G).sqrt()),Kany=str((J*Y).sqrt()),slope_mu=str(m*m*P*1000000/B))
def run():
    tabs=json.loads((ROOT/'beam_band.json').read_text(),parse_float=str)
    return dict(bands=[verify(t)for t in tabs],point=point())
if __name__=='__main__':print(json.dumps(run(),indent=2))
