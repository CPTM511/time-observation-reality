"""Theoretical additional-basis forecasts, not laboratory readings.
Compute by ordinary projective rotations on all 20 spins independently of
the reduced density matrices and of the interaction expectation calculation.
"""
from rates import *
from scipy.linalg import expm
from audit_ions import X,Y,Z,I,kron
from itertools import combinations
from math import comb


def hadamard(a):
    # Unnormalized Walsh transform in the binary word order.
    v=a.copy();i=1
    while i<len(v):
        t=v.reshape(-1,2,i)
        b=t[:,0,:].copy()
        t[:,0,:]+=t[:,1,:]
        t[:,1,:]=b-t[:,1,:]
        i*=2
    return v


def energy_table(K):
    f=np.zeros(2**20)
    for i,j in combinations(range(20),2):
        f[(1<<(19-i))+(1<<(19-j))]=K[i,j]
    return hadamard(f)


def rotation_phase(angles):
    # U has measurement rows (1, ±exp(-i angle))/sqrt(2)
    v=np.ones(1,dtype=complex)
    for phi in angles:v=np.kron(v,np.array([1.,np.exp(-1j*phi)]))
    return v


def stats(p,f):
    mu=float(np.sum(p*f));sd=float(np.sqrt(np.sum(p*(f-mu)**2)))
    return mu,sd


def pauli_design():
    # Positions with the same residue must be an antichain.
    code=list(combinations(range(5),2))[:7]
    labels=[''.join('Y'if b in code[i//3]else'X'for i in range(20))for b in range(5)]
    uncovered=[(i,j)for i in range(20)for j in range(20)if i!=j and i%3==j%3]
    verify(len(uncovered)==114 and all(any(l[i]+l[j]=='YX'for l in labels)for i,j in uncovered),'cover')
    verify(max(comb(q,q//2)for q in range(5))<7,'Sperner lower bound')
    return labels


def arbitrary_small():
    # Include arbitrary complex initial mixed states, not just parity eigenstates.
    rng=np.random.default_rng(200120)
    err=0;wrong=0
    for n in range(2,6):
        x=[];y=[];z=[]
        for axis,ops in zip((X,Y,Z),(x,y,z)):
            ops.extend(kron(axis if p==i else I for p in range(n)) for i in range(n))
        G=sum((-1)**i*op/2 for i,op in enumerate(z));M=2*G/n
        for _ in range(14):
            H=sum(rng.normal()*op for op in z)+sum(2*rng.normal()*(x[i]@x[j])for i,j in combinations(range(n),2))
            a=rng.normal(size=H.shape)+1j*rng.normal(size=H.shape)
            rho=a@a.conj().T;rho/=np.trace(rho)
            beta=rng.uniform(.08,.48)
            sigma=expm(-beta*H);sigma/=np.trace(sigma)
            v,c=np.linalg.eigh(sigma)
            K=(c*(-np.log(v)))@c.conj().T
            vals=np.linalg.eigvalsh(rho)
            S=-sum(vals*np.log(vals))
            def rel(sign,A=G):
                U=expm(-1j*sign*np.pi/4*A)
                return np.trace((U@rho@U.conj().T)@K)-S
            deriv=np.trace(1j*(H@M-M@H)@rho)
            dcalc=2*(rel(-1)-rel(1))/(beta*n)
            err=max(err,abs(dcalc-deriv))
            wrong=max(wrong,abs(2*(rel(-1,sum(z)/2)-rel(1,sum(z)/2))/(beta*n)-deriv))
    verify(err<1e-8 and wrong>1e-3,'thermal identity')
    print('56 mixed states, maximum entropy-difference error',err,'wrong-axis error',wrong)


def run(src,out,exe):
    h,w,mats,hidden=structure(src)
    C=w*signs[:,None]
    Hatt=np.load(Path(out)/'reference_yx.npy',allow_pickle=False)
    ones=np.ones(20)
    phases={k:rotation_phase(a*np.pi/4) for k,a in
            [('plus',signs),('minus',-signs),('xx',0*ones),('yy',2*ones),('uniform',ones)]}
    tables=[energy_table(C*mask)for mask in (ones,hidden)]
    tablesY=[energy_table(C*mask*signs[:,None]*signs)for mask in (ones,hidden)]
    for tab in tables:
        rg=np.ptp(tab)
        print('range',tab.min(),tab.max(),rg,'per sign',math.ceil(rg*rg*np.log(1600)/400))
    seq,m,rem=evolution(exe,h,h['times'][1:])
    zero=np.zeros(len(indices),dtype=complex);zero[initial]=1
    rows=[]
    err=0.
    for t,psi in enumerate([zero,*seq]):
        full=np.zeros(2**20,complex);full[indices]=psi
        samp={}
        for name,ph in phases.items():
            p=abs(hadamard(full*ph))**2/len(full)
            verify(abs(p.sum()-1)<1.e-8,'Born probabilities')
            samp[name]=[stats(p,f)for f in (tablesY if name=='yy'else tables)]
        for k,mask in enumerate((ones,hidden)):
            r={a:samp[a][k][0] for a in samp}
            d=float(np.sum(w*mask*Hatt[t]))
            recovered=r['plus']-r['minus']
            single=2*r['plus']-r['xx']-r['yy']
            control=2*r['uniform']-r['xx']-r['yy']
            err=max(err,abs(recovered-d),abs(single-d))
            rows.append(dict(time=t,ms=t/2,group='hidden' if k else 'all',slope=d,
                        two=recovered,one=single,control=control,
                        **r,**{'sd_'+a:samp[a][k][1] for a in samp}))
        print(t,'full',*(round(rows[-2][a],4)for a in ('slope','plus','minus','one','control')))
    verify(err<1e-7,('identity error',err))
    print('20 spins worst error',err)
    write(Path(out)/'new_settings.csv',rows)
    print('Pauli design',pauli_design())
    arbitrary_small()


if __name__=='__main__':run(*sys.argv[1:])
