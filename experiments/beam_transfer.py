"""Finite-alpha bound on a ratio between the first and last physical redshifts.
Contract the robust upper proof with interval boxes for changes to the table."""
from beam_dust_cert import *
def load(t):return json.loads((ROOT/(t+'.json')).read_text(),parse_float=str)
def prepare():
    tab=load('beam_menu')['main']
    us,y,V=data(tab)
    R=rad(len(y),A(tab['R']))[1]
    F,v,P,Q,b,g,_=reference(tab,us)
    d=[a-b for a,b in zip(v,y)]
    lam=A(tab['scale'])
    er=norm([s-lam*z for s,z in zip(g,inv(d,V))],V)
    wh=distance(v,y,V)
    gap=lam/4*(R*R-wh*wh)+er*(R+wh)/2
    tests=[dict(m='0',F=F,v=v,P=P,Q=Q,b=b,g=g,lam=lam,er=er,gap=gap)]
    src=load('beam_matter')[1:]
    cert=load('beam_dust_cert')
    for tr,rec in zip(src,cert):
        assert tr['m']==rec['m']
        v=list(map(A,rec['reference']));F=A(rec['lower']).union(A(rec['upper']))-A(0)
        # use stored upper rather than a new center-plus-gap
        la=A(tr['scale'])
        u=list(map(A,tr['price']))
        p=list(map(A,tr['P']))
        q=[]
        m=A(tr['m'])
        for i in range(5):
            Y=(1+A(tr['z'][i]))*v[2*i+1]
            D=3*m*(1+A(tr['z'][i]))*Y**2/2
            r=[Y,D,1/p[i],p[i]]
            U=us[i+1]-us[i]
            n=int(float(U)*rec['nrate'])+1
            for j in range(n):r,*_=step(r,u[i],U/n)
            q.append(r[-1])
        t=A(tr['tau'])
        b=[a-w for a,w in zip(p+[A(0)],[A(0)]+q)]
        g=[]
        for j,h in enumerate(b):
            g.extend([(u[j-1] if j else 0)-(u[j] if j<len(u)else 0),h/v[2*j+1]])
        _,d=backwards(m,v[1],A(1),1+A(tr['z'][0]))
        g[0]+=t;g[1]-=t*d
        tests.append(dict(m=tr['m'],F=A(rec['upper']),g=g,b=b,lam=la,v=v,er=A(rec['error']),gap=A(0)))
    return tests,us,y,V,R,tab
def apply(par,alpha):
    tests,u,y,V,R,raw=par
    a=alpha*A(3).sqrt()
    assert a<1
    e=[t*a/(1-a)for t in u]
    sig=[V[i][i].sqrt()for i in range(1,len(y),2)]
    high=[p+R*s for p,s in zip(y[1::2],sig)]
    D=[]
    for q,x,h in zip(e,u,high):
        D.extend([x.exp()*h*(1+a)*(2*q).expm1()/2,h*((1+a)*(2*q).exp()-1)])
    lo=[p-R*s-v for p,s,v in zip(y[1::2],sig,D[1::2])]
    hi=[p+v for p,v in zip(high,D[1::2])]
    assert min(lo)>0
    U=u[-1]-u[0]
    d=A(raw['bounds'][1]['pure'])
    c=[A(0)]*len(y);c[1]=A(1);c[-1]=-d
    res=plus(mulsum(y,c)+R*norm(c,V))
    w=(d+res/lo[-1]).log()+((1+a)/(1-a)).log()
    # J^2 <= alpha^2(U+J)(w+J)
    r=alpha**2
    radial=(r*(U+w)+(r*r*(U+w)**2+4*r*(1-r)*U*w).sqrt())/(2*(1-r))
    rows=[]
    for t in tests:
        g=t['g'];b=t['b'];la=t['lam'];v=t['v'][1::2]
        N=[plus(-x)for x in b]
        if t['m']=='0':
            for j,(p,q) in enumerate(zip(t['P'],t['Q'])):
                h=plus(p-q)*hi[j]/v[j+1]
                N[j]+=2*h
                assert h*2*((hi[j]/lo[j+1]).log()+(v[j]/v[j+1]).log())/p.min(q)<1
        eta=[n*(s/l)**2/la for n,s,l in zip(N,sig,lo)]
        assert max(eta)<1
        # In the extra error term use triangle for the white norm of the shift.
        # Taking absolute gradient on the full shift already includes all rounding residuals.
        add=mulsum([abs(x)for x in g],D)/2
        rem=sum((n*(v/l)**2/(1-h) for n,v,l,h in zip(N,D[1::2],lo,eta)),A(0))/4
        slab=A(3).sqrt()*(e[0]+e[-1])
        value=alpha*(t['F']+t['gap']+add+rem+slab)
        rows.append(dict(m=t['m'],direct=str(value.upper()),linear=str(add),quad=str(rem),end=str(slab),eta=str(max(eta))))
    return dict(alpha=str(alpha),radial=str(radial),changed=[str(x)for x in D],tests=rows)
if __name__=='__main__':
    p=prepare()
    print(json.dumps([apply(p,A(a))for a in ['.00001','.00015','.0005','.001','.003','.005']],indent=2))
