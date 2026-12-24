"""Random finite inversions. Responses computed independently of the inverse."""
from orbit import *
from pathlib import Path
import csv
path=Path(__file__).parent/'results'
path.mkdir(exist_ok=True)

def report(file,fields,rows):
    with (path/(file+'.csv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows([format(x,'.10g') if isinstance(x,(float,np.floating)) else x for x in row] for row in rows)
    print(file,len(rows))

def haar(rng,d):
    v,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return v*np.sign(r.diagonal())

def direct_g(rho):
    k=negl(rho)
    return lambda a:float(np.trace(rho@(a@k@a-k@a@a)).real)

def symmetric_mid(c):
    return brentq(lambda b:(b-1)*np.log(b)-(c-b)*np.log(c/b),1,c,xtol=1.e-15)

def distance(a,b):return np.abs(np.linalg.eigvalsh(a-b)).sum()/2

def inverse():
    rng=np.random.default_rng(24001)
    cases=[]
    for d in range(2,9):
        for n in range(1,d+1):
            for rep in range(3):
                ranks=np.ones(n,dtype=int)+rng.multinomial(d-n,[1/n]*n)
                vals=np.cumsum(rng.uniform(.3,1.7,size=n))
                cases.append(('rand',vals,ranks))
    for c in [1.5,2.5,4,6,10,15,21,39]:
        for m in [1,2]:
            cases.append(('symmetric',np.array([1,symmetric_mid(c),c]),np.array([m,1,m])))
    rows=[]
    for j,(src,vals,ranks) in enumerate(cases):
        n=len(vals)
        d=sum(ranks)
        p=np.repeat(vals/(vals@ranks),ranks)
        v=haar(rng,d)
        rho=from_eigs(p,v)
        single=instrument(rho)
        g0=direct_g(rho)
        track=[0,0.]
        def read(u):
            track[0]+=1
            return single(u)
        def g(A):
            f=from_reflections(read,A)
            track[1]=max(track[1],abs(f-g0(A)))
            return f
        # Full scalar-reflection conversion on one case per dimension and on hard examples
        exactpath=(j%3==0 or src=='symmetric')
        def fast_g(a):
            track[0]+=1
            return g0(a)
        a,b=reconstruct(d,g if exactpath else fast_g,single,rng)
        e1=min(distance(x,rho) for x in a)
        e1b=min(distance(x,rho) for x in b)
        assert len(b)==1+(n==2) and e1b<1.e-7, (j,n,ranks,e1b,len(a),len(b))
        assert len(a)==1+(n==2 or src=='symmetric')
        twoR=instrument(np.kron(rho,rho))
        r2,den=two(d,lambda P,Q:twoR(reflector(np.kron(P,Q))))
        e2=distance(rho,r2)
        assert e2<1.e-10
        rows.append([j,src,d,n,'-'.join(map(str,ranks)),'R' if exactpath else 'g',*track,len(a),len(b),e1,e1b,den,e2])
    report('inversion','id pattern d n ranks input calls max_g_error solutions_g solutions_full Dmin_g Dmin_full hQ D_two',rows)
    print('max errors',np.max(np.array(rows)[:,[7,10,11,13]].astype(float),axis=0))
    print('R and counts by n, #ambiguous curvature',sum(r[5]=='R' for r in rows),np.bincount([r[3] for r in rows]),sum(r[8]>1 for r in rows))

def twogaps():
    rng=np.random.default_rng(24002)
    rows=[]
    for r in range(1,8):
        for s in range(1,r+1):
            for t in (.002,.08,.4,.88,.999):
                d=r+s
                delta=t/r
                first=np.array([1+s*delta,1-r*delta])/d
                second=solve2(weights(first),[r,s])[0]
                F,S=[np.repeat(p,[r,s]) for p in (first,second)]
                k1,k2=-np.log(F),-np.log(S)
                entgap=F@k1-S@k2
                purgap=S@S-F@F
                assert (r>s and purgap>0 and entgap>0) or (r==s and max(abs(purgap),abs(entgap))<1e-11)
                v=haar(rng,d)
                u=instrument(from_eigs(F,v))
                w=instrument(from_eigs(S,v))
                x=[haar(rng,d) for _ in range(12)]
                dev=max(abs(u(a)-w(a)) for a in x)
                assert dev<1e-10
                rows.append([r,s,delta,second[0]-second[1],entgap,purgap,dev,(k2[-1]-k2[0])/(k1[-1]-k1[0])])
    report('binary','r s delta delta_alt Sgap puritygap max_R_diff K_gap_ratio',rows)
    print(max(x[-2] for x in rows))

if __name__=='__main__':
    inverse()
    twogaps()
