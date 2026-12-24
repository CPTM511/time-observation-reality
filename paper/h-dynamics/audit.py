"""Checks for the sign of the cycle, noncommuting phase averages, gauge, NMR bound."""
from energy import *
from itertools import product

def additional():
    rng=np.random.default_rng(170099)
    rows=[]
    for d in range(2,9):
        for _ in range(16):
            rho,_=random_problem(rng,d)
            tau,_=random_problem(rng,d)
            k,l=negl(rho),negl(tau)
            _,v=eigh(rho)
            _,w=eigh(k-l)
            pi=np.arange(d)
            pi[0],pi[-1]=pi[-1],pi[0]
            mass=np.array([(adj(v)@state@v)[-1,-1].real-(adj(v)@state@v)[0,0].real for state in (rho,tau)])
            gaps=np.array([(adj(w)@K@w)[-1,-1].real-(adj(w)@K@w)[0,0].real for K in (k,l)])
            pred=mass[0]*gaps[0]-mass[1]*gaps[1]
            vals=[]
            u=instrument(rho)
            r=instrument(tau)
            for sign in product([-1,1],repeat=d-1):
                a=w*np.array((1,)+sign)@adj(v)
                b=w[:,pi]*np.array((1,)+sign)@adj(v)
                vals.append(u(a)-r(a)-u(b)+r(b))
            err1=abs(np.mean(vals)-pred)
            err2=0
            if d>2:
                p=eigh(rho)[0][:3]
                c=cycle([v[:,i:i+1] for i in range(3)])
                err2=abs(u(c)-u(adj(c))+np.linalg.det(np.column_stack([np.ones(3),p,np.log(p)])))
            assert max(err1,err2)<1.e-12
            rows.append([d,err1,err2])
    report('phases','d error_phase error_cycle_zero_if_d2',rows)
    print('phase and cycle',np.max(rows,axis=0))

def witness():
    rng=np.random.default_rng(170100)
    rows=[]
    for _ in range(100):
        # random faithful, arbitrary extra correlations, make B marginal diagonal
        state,_=random_problem(rng,4)
        B=np.einsum('aiaj->ij',state.reshape((2,2,2,2)))
        _,V=eigh(B)
        T=np.kron(I,V)
        w=adj(T)@state@T
        read=joint_read(w,H,H)
        excess=[]
        for a,b,t in product((X,Y),(X,Y),(-1.,1.)):
            P=spin(a)
            Q=spin((3*Z+t*b)/np.sqrt(10))
            excess.append(abs(read(P,Q)-read(I-P,Q))-abs(read(I,Q)))
        bound=(6*max(abs(w[1,2].real),abs(w[1,2].imag))-abs(np.trace(w@np.kron(I,Z))))/10
        assert max(excess)>=bound-1e-13
        rows.append([max(excess),bound,max(excess)-bound])
    report('general_witness','excess lower margin',rows)
    print('NMR lower',min(r[2] for r in rows))

if __name__=='__main__':
    additional()
    witness()
