"""Independent and correlated preparations, changes of the mean additive reading.
Micadei et al. inputs are published summaries, no reconstruction from raw shots.
"""
from test_orbit import *

def single_read(w,H):
    return lambda U:float(np.trace(H@(U@w@adj(U)-w)).real)

def joint_read(w,H,G):
    op=np.kron(H,np.eye(len(G)))+np.kron(np.eye(len(H)),G)
    r=single_read(w,op)
    return lambda P,Q:r(reflector(np.kron(P,Q)))

def centered(a):
    return a-np.trace(a)*np.eye(len(a))/len(a)

def random_problem(rng,d):
    u=haar(rng,d); v=haar(rng,d)
    z=rng.uniform(.05,2,d)
    return from_eigs(z/sum(z),u),centered(from_eigs(rng.normal(size=d),v))

def blind():
    rng=np.random.default_rng(170097)
    rows=[]
    for d in [2,3,4,5,6]:
        for n in [2,3,5]:
            for rep in range(4):
                rho,h=random_problem(rng,d)
                tau,g=random_problem(rng,n)
                state=np.kron(rho,tau)
                I=np.eye(d)
                J=np.eye(n)
                R=joint_read(state,h,g)
                # Q chosen by calibration on the reference alone
                Q=max(map(pure,statelist(n)),key=lambda Q:abs(R(I,Q)))
                den=R(I,Q)
                reco=tomo(d,lambda P:.5+.5*(R(P,Q)-R(I-P,Q))/den)
                # recover H by fitting scalar reflection changes, Hilbert-Schmidt traceless gauge
                Vs=[reflector(pure(haar(rng,d)[:,0])) for _ in range(3*d*d)]
                Ch=[V@reco@V-reco for V in Vs]
                B=basis(d)
                T=np.einsum('aij,bji->ab',Ch,B).real
                z=np.array([R((I-V)/2,J) for V in Vs])
                coeff,_,rank,s=np.linalg.lstsq(T,z,rcond=1.e-10)
                est=centered(np.tensordot(coeff,B,1))
                assert rank==d*d-1 and norm(est-h)<2e-10 and norm(reco-rho)<1e-10
                # Construct a correlated alternative that duplicates every joint mean readout
                t=.61
                w=t*state+(1-t)*np.eye(d*n)/(d*n)
                he=np.kron(h,J)+np.kron(I,g)
                honest=single_read(state,he)
                alt=single_read(w,he/t)
                err=0
                for _ in range(8):
                    U=haar(rng,d*n)
                    err=max(err,abs(honest(U)-alt(U)))
                assert err<1e-12
                rows.append([d,n,rep,den,distance(rho,reco),rank,norm(est-h),err,
                             distance(t*rho+(1-t)*I/d,reco)])
    report('mean_energy','d n run anchor D_est rank H_error correlated_readout_error correlated_state_bias',rows)
    print('max errors',np.max(np.array(rows)[:,[4,6,7]],axis=0),'hidden bias',min(r[-1] for r in rows),max(r[-1] for r in rows))

I=np.eye(2)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
H=np.diag([0,1])
def spin(u):
    return (I+u)/2

def nmr():
    lines=[]; summaries=[]
    # Table SI, arXiv:1711.03323 p.7, central values, component uncertainties 0.01.
    states=[('uncorrelated',.29,.22,.00,-.01),
            ('phase_pi',.28,.24,-.19,0.),
            ('phase_minus_pi_over_two',.32,.21,-.01,-.17)]
    for name,pA,pB,re,im in states:
        w=np.kron(np.diag([1-pA,pA]),np.diag([1-pB,pB])).astype(complex)
        w[1,2]=re+1j*im; w[2,1]=re-1j*im
        vmin=np.linalg.eigvalsh(w).min()
        assert vmin>0
        cr=joint_read(w,H,H)
        pair=[]
        for i,a in (('X',X),('Y',Y)):
            P=spin(a)
            for j,b in (('X',X),('Y',Y)):
                for sign in (1,-1):
                    Q=spin((3*Z+sign*b)/np.sqrt(10))
                    read1=cr(P,Q);read2=cr(I-P,Q);read3=cr(I,Q)
                    cond=.5+.5*(read1-read2)/read3
                    excess=abs(read1-read2)-abs(read3)
                    pair.append(excess)
                    lines.append([name,i,j,sign,read1,read2,read3,cond,excess])
        bound=(6*max(abs(re),abs(im))-(1-2*pB))/10
        check=(6*max(0,max(abs(re),abs(im))-.01)-(1-2*(pB-.01)))/10
        assert abs(max(pair)-bound)<1.e-13
        summaries.append([name,pA,pB,re,im,vmin,max(pair),check])
    report('nmr_controls','state i j tilt_sign C_PQ C_complementQ C_IQ inferred_p excess',lines)
    report('nmr_summary','state pA pB real_alpha imaginary_alpha mineig_model excess_model lower_box',summaries)
    print('NMR',summaries)

if __name__=='__main__':
    blind()
    nmr()
