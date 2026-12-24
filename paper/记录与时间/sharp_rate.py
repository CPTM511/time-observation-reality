"""A sharp unknown-state obstruction and an extra measured constraint.
Runs after rates.py. Uses no new experimental files. Bound on a known
20-spin model, not an independent measurement of its actual calibration.
"""
from rates import *
from audit_ions import X,Y,Z,I,kron
from scipy.optimize import minimize_scalar


def operators_group(J):
    out=[]
    for r in range(3):
        g=range(r,20,3)
        V=sum(((-1)**a*J[a,b]/5)*kron(Y if k==a else X if k==b else I for k in g)
               for a in g for b in g if a!=b)
        M=sum(((-1)**a/20)*kron(Z if k==a else I for k in g)for a in g)
        out.append((V,M))
    return out


def verify_witness(blocks,fixed=False):
    # Global 10-excitation sectors for fixed; even parity sectors otherwise.
    import itertools
    err=0.;total=0.;reverse=0.;mag=0.
    levels=[]
    for (v,m),pick in zip(blocks,[3,4,3] if fixed else [1,0,1]):
        n=len(v).bit_length()-1
        count=np.bitwise_count(np.arange(len(v)))
        sel=(count==pick) if fixed else (count%2==pick)
        ds,q=np.linalg.eigh(v[sel,:][:,sel])
        x=np.zeros(len(v),complex);x[sel]=q[:,-1]
        total+=np.vdot(x,v@x).real
        reverse+=np.vdot(x.conj(),v@x.conj()).real
        mag+=np.vdot(x,m@x).real
        if fixed:
            levels.append([np.linalg.eigvalsh(v[count==k,:][:,count==k]).max() for k in range(n+1)])
        for axis in (X,Y,Z):
            _,mat=np.linalg.eigh(axis)
            u=kron(mat.conj().T for _ in range(n))
            err=max(err,max(abs(abs(u@x)**2-abs(u@x.conj())**2)))
    verify(err<1.e-11 and abs(total+reverse)<1.e-8,'invisible direction')
    if fixed:
        optimum=max(sum(levels[g][i]for g,i in enumerate(t))for t in
                    itertools.product(range(8),range(8),range(7))if sum(t)==10)
        verify(abs(optimum-total)<1.e-9,'excitation-sector optimum')
    print('fixed ten' if fixed else 'even sector','strongest +/-',total,reverse,'m',mag,'max outcome error',err)
    return total


def bound_exact(source,lam,steps=170):
    # For lambda >= 0 rotate V and M; add diagonal lambda*g/20 for positivity.
    # A strictly positive test vector suffices for the upper bound irrespective
    # of whether the power iteration has converged.
    verify(lam>=0 and isinstance(lam,int),'lambda')
    j=json.loads((Path(source)/'couplings.json').read_text(),parse_float=Decimal)['J']
    total=Q(0)
    for r in range(3):
        g=list(range(r,20,3));d=1<<len(g)
        nbr=[[]for s in range(d)]
        for a,i in enumerate(g):
            for b,l in enumerate(g[:a]):
                k=max(j[19-i][19-l],j[19-l][19-i])
                weight=math.ceil(abs(Q(k))*8*grid/20)
                for s in range(d):
                    if ((s>>a)^(s>>b))&1==0:
                        nbr[s].append((s^(1<<a)^(1<<b),weight))
        diag=[(len(g)-s.bit_count())*lam*(grid//10) for s in range(d)]
        def mat(v):return [sum(w*v[k]for k,w in row)+diag[s]*v[s]for s,row in enumerate(nbr)]
        v=[1]*d
        for it in range(steps):
            y=[v0*(18*grid)+x for v0,x in zip(v,mat(v))]
            # Normalization with a floor avoids large integers and zero entries.
            shift=max(0,max(y).bit_length()-155)
            v=[max(1,q>>shift)for q in y]
        w=mat(v)
        total+=max(Q(x,y*grid)for x,y in zip(w,v))-Q(len(g)*lam,20)
    return math.ceil(total*10**5)/1e5


def run(src,out):
    p=Path(out)
    data,labels=load(src)
    h,w,mats,missing=structure(src)
    J=np.array(h['J'])[::-1,::-1]
    blocks=operators_group(J)
    worst=verify_witness(blocks,False)
    verify_witness(blocks,True)
    bound0=bound_exact(src,0)
    verify(worst<bound0<worst+.0002,'worst case')
    print('certified upper',bound0)
    amp=sum(np.abs(k).sum()for k in mats.values())
    alpha=.01/(2*8*13)
    # Theory is used only to construct a state compatible with the selected scores.
    # It is not used in the upper bound on the unmeasured terms.
    refs=np.load(p/'reference_yx.npy',allow_pickle=False)
    stored=np.load(Path(src)/'ideal_marginals.npy',allow_pickle=False)
    def magnet(t):
        return sum(signs[i]*np.trace(stored[t,min(i,17)]@kron(Z if k==i else I for k in range(min(i,17),min(i,17)+3))).real
                   for i in range(20))/20
    def runavg(v):return -bet_upper(-v,alpha),bet_upper(v,alpha)
    table=[]
    for t,raw in enumerate(data):
        z=(1.-2*((raw[0,:,None]>>(19-sites))&1))@signs/20
        xz=z.mean()
        lo,hi=runavg(z)
        resid=xz-.93*magnet(t)
        ok=abs(resid)<=.07 and lo<=xz<=hi
        # The best possible M-dependent correction to the ideal infinite-shot minimax error
        # is a support function. Use integer lambda only for the numerical upper bound.
        target=max(0.,lo,-hi)
        def calc(a):return sum(np.linalg.eigvalsh(V+a*M).max()for V,M in blocks)-a*target
        lam=0 if target<=0 else round(minimize_scalar(calc,bounds=(0.,5000.),method='bounded').x)
        bound=bound_exact(src,lam)
        verify(calc(lam)+lam*target<=bound+1.e-8,'support bound')
        tail=bound-lam*target
        below=0.;above=0.;obs=0.
        for b,op in mats.items():
            v=(1.-2*((raw[b,:,None]>>(19-sites))&1))*np.array([1-2*c.islower()for c in labels[b]])
            scale=np.abs(op).sum()
            values=np.sum((v@op)*v,axis=1)
            l,u=runavg(values/scale)
            below+=scale*l;above+=scale*u;obs+=values.mean()
            ok=ok and l*scale<=.93*np.sum(op*refs[t])<=u*scale
        verify(ok,'necessity: simultaneous score feasibility')
        low=below-tail;high=above+tail
        # Simpler range-only version, with no extra independence across settings.
        radius=np.sqrt(2*np.log(1/alpha)/len(z))
        mag_low=max(0.,abs(xz)-radius)
        a0=0 if mag_low<=0 else round(minimize_scalar(
              lambda a:calc(a)+a*(target-mag_low),bounds=(0.,5000.),method='bounded').x)
        htail=bound_exact(src,a0)-a0*mag_low
        hlow=obs-amp*radius-htail;hhigh=obs+amp*radius+htail
        bias=max(0.,-high,low)/(2*(amp+lam))
        table.append(dict(time=t,ms=t*.5,raw_m=xz,mag_lo=lo,mag_hi=hi,omega=lam,
                 support_bound=bound,missing=tail,obs_lo=below,obs_hi=above,
                 low=low,high=high,eps_sufficient=bias,mixture=.93,
                 neel=(.07+resid)/2,inverted=(.07-resid)/2,hoeffding_omega=a0,
                 hoeffding_missing=htail,hoeffding_lo=hlow,hoeffding_hi=hhigh))
        print(t,lam,*(round(x,6)for x in (target,tail,low,high,bias,hhigh)))
    write(p/'sharp_rates.csv',table)


if __name__=='__main__':run(*sys.argv[1:])
