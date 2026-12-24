"""Independent reverse construction using four real unit vectors."""
from three import *
def swap_orthogonal(u,v):
    # Maps the lists u to v via an isometry, then swaps them. The columns are
    # embedded in two distinct R^4 spaces. The rank may be one.
    l,_,rh=np.linalg.svd(v.T@u)
    m=l@rh
    assert np.max(abs(u@m.T-v))<2e-9
    z=np.zeros((4,4))
    return np.block([[z,m.T],[m,z]])
def realize(a,b,c,d):
    W=np.stack([a,b,c,d])
    G=W@W.T
    assert np.max(abs(G.diagonal()-1))<1e-9
    x=np.clip(G[0,1],-1.,1.)
    assert abs(x-G[2,3])<1e-9
    e=np.eye(4)[0]
    f=np.array([x,sqrt(max(0,1-x*x)),0,0])
    Q=[swap_orthogonal(np.stack(u),np.stack(v))for u,v in
       [((e,),(a,)),((e,f),(b,a)),((e,f),(c,d))]]
    ans=model(pure(np.r_[e,np.zeros(4)]),Q)
    target=[x,G[1,2],G[0,2],(G[1,2]+G[0,3])/2,(G[0,2]+G[1,3])/2]
    assert np.max(abs(np.array(target)-ans[:5]))<1e-8
    return ans
def run():
    rng=np.random.default_rng(671452)
    rows=[]
    for i in range(250):
        x=rng.uniform(-1,1) if i>=2 else float(2*i-1)
        a,p=basis(rng,4,True)[:2]
        c,q=basis(rng,4,True)[:2]
        if i<2:
            a,c=np.eye(4)[:2]
        b=x*a+sqrt(1-x*x)*p
        d=x*c+sqrt(1-x*x)*q
        rows.append([i,*realize(a,b,c,d)])
    write('sufficiency','index '+names,rows)
    rows=[]
    for i in range(250):
        x=rng.uniform(.0001,.9999)
        r=sqrt(2*(1-x))
        t=rng.uniform(1-x,r)
        a=np.eye(4)[0];b=x*a+sqrt(1-x*x)*np.eye(4)[1]
        ang=0 if i%3==0 else (pi if i%3==1 else rng.uniform(0,2*pi))
        v=(a+b)/np.linalg.norm(a+b)
        c=t/r**2*(b-a)+sqrt(1-t*t/r**2)*(cos(ang)*v+sin(ang)*np.eye(4)[2])
        d=x*c+sqrt((1-x*x)/(r*r-t*t))*(a-b+t*c)
        ans=realize(a,b,c,d)
        lowerxy=fixed(*ans[:3])
        assert ans[6]>=1-1e-11
        assert abs(lowerxy-ans[7])<2e-9
        rows.append([i,ang,*ans,lowerxy])
    write('fixed','index angle '+names+' pointwise_lower',rows)
def extreme():
    a=np.array([1.,0,0,0])
    b=np.array([.5,sqrt(.75),0,0])
    c=b-a
    rows=[]
    for phi in np.linspace(0,2*pi,49):
        d=.5*c+sqrt(.75)*(cos(phi)*(a+b)/sqrt(3)+sin(phi)*np.eye(4)[2])
        z=realize(a,b,c,d)
        assert abs(z[5]-1/16)<1e-11 and abs(z[7]-.375)<1e-11
        rows.append([phi,*z])
    write("maximal","phi "+names,rows)
if __name__=='__main__':run();extreme()
