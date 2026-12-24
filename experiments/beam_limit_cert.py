"""Sharp maximum matter and sharp near-boundary asymptotic constant. Arb balls."""
from beam_dust_cert import *
rlo,rhi=rad(12,A('4.585419262999085'))
def fixed(m,b,z):
    v=[];da=[];db=[]
    L=I=A(0);r=A(1)
    for t in z:
        y=1000/(b+m*t**3).sqrt()
        seg,j=backwards(m/A(1000000),y,r,t,184)
        L+=seg;I+=j*y**3
        v.extend([L,y])
        db.extend([-I/2000000,-y**3/2000000])
        da.extend([-(L-b*I/1000000)/(2*m),-t**3*y**3/2000000])
        r=t
    return v,da,db
def test(m,b,z,y,V):
    v,da,db=fixed(m,b,z)
    d=[r-t for r,t in zip(v,y)]
    h=inv(d,V)
    return mulsum(d,h)-rlo.union(rhi)**2,mulsum(db,h),mulsum(da,h),v,h
def enclose(t):
    us,y,V=data(t)
    z=[1+A(r)for r in t['z']]
    m0,b0=map(A,t['point'])
    dm=A('2e-9');db=A('1e-6')
    m=m0+arb(0,dm);b=b0+arb(0,db)
    a,p,c,v,h=test(m,b,z,y,V)
    assert c>0
    edges=[]
    for k in [-1,1]:
        # mean-value errors bounded on the full parameter box
        f0=test(m0+k*dm,b0,z,y,V)[0]+arb(0,2*abs(p)*db)
        f1=test(m,b0+k*db,z,y,V)[1]
        assert k*f0>0 and k*f1>0,(f0,f1)
        edges.append([str(f0),str(f1)])
    return m,b,z,us,y,V,v,h,edges
def main():
    t=json.loads((ROOT/'beam_limit.json').read_text(),parse_float=str)
    m,b,z,us,y,V,v,h,edges=enclose(t)
    m/=A(1000000)
    tau=sum(h[::2]);assert tau>0
    tariffs=[sum(h[2*j+2::2])for j in range(len(z)-1)]
    L,ds=backwards(m,v[1],A(1),z[0])
    p=v[1]*(h[1]+tau*ds)
    ps=[];J=A(0);B=m*tau*(v[1]*ds-L)/2;eta=A(0);mind=A(2000)
    for i,g in enumerate(tariffs):
        t=z[i];Y=t*v[2*i+1];D=3*m*t*Y**2/2
        vals=[Y,D,1/p,p]; assert p>0
        T=us[i+1]-us[i]
        n=int(float(T)*345)+1
        for j in range(n):
            vals,two,ds,pt=step(vals,g,T/n,order=15,frozen=True)
            assert ds>0 and pt>0
            J+=two[1];mind=mind.min(ds)
        u=v[2*i+3]
        q=vals[-1]
        ps.append([str(p),str(q)])
        B+=m*(q-p-g*(v[2*i+2]-v[2*i]))/2
        k=2*i+3
        eta=eta.max(plus(-h[k]*u)*V[k][k]/(y[k]-rhi*V[k][k].sqrt())**2)
        p=q+h[k]*u
    assert eta<1 and J>0 and B>0 and p.contains(0)
    # sqrt law in m and in m times 10^6
    K=J*B
    return dict(m=str(m),C=str(b/A(1000000)),mu_scale=str(m*A(1000000)),edges=edges,
             J=str(J),B=str(B),K=str(K),sqrt_mu=str(K.sqrt()/(m*1000)),sqrt_relative=str((K/m).sqrt()),
             s=ps,minsp=str(mind.lower()),eta=str(eta),tau=str(tau),tariffs=list(map(str,tariffs)))
if __name__=='__main__':print(json.dumps(main(),indent=2))
