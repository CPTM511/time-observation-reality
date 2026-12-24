"""Clock label populations, partial transpose, and a cycle obstruction."""
from history import *
from scipy.optimize import linprog

def pc(M,d):
    return M.reshape(d,d,d,d).transpose(2,1,0,3).reshape(d*d,d*d)
def populations(rho,d):
    return np.diag(rho).reshape(d,d).real
def opposite(pop,sys):
    d=len(pop)
    MM=np.diag(pop.ravel()).astype(complex)
    MM[::d+1,::d+1]=sys-np.diag(np.diag(sys))+np.diag(np.diag(pop))
    return MM
def middle(P,w):
    d=len(w)
    return opposite(P,np.outer(w,w.conj()))

def check_inverse():
    rg=np.random.default_rng(94103)
    rows=[];coarse=[]
    for d in range(2,9):
        S=2**np.arange(d)-1
        for name,C,rev in [('same',S,False),('reflected',max(S)-S,True)]:
            energies=(C[:,None]+S[None,:]).ravel()
            for k in range(24):
                W=rg.normal(size=(d*d,d*d))+1j*rg.normal(size=(d*d,d*d))
                if k<8:
                    a=rg.normal(size=2*d)+1j*rg.normal(size=2*d)
                    a=np.kron(a[:d],a[d:])
                    W=a[:,None]
                elif k<16:W=W[:,:1]
                R=twirl(W@W.conj().T,energies)
                R/=R.trace()
                P=populations(R,d)
                sig=condition(R,C,0.)
                A=opposite(P,sig)
                X=A if rev else pc(A,d)
                Y=pc(R,d)
                C1=S if rev else max(S)-S
                err=max(np.max(abs(X-R)),np.max(abs(condition(Y,C1,.22)-condition(R,C,.22))))
                ev=np.linalg.eigvalsh(Y)[0]
                p=np.trace(P)
                g=sig.sum().real-1.
                lo,hi=(-p,(d-1)*p) if rev else (p-1,1-p)
                assert err<1.e-12 and lo-1.e-11<=g<=hi+1.e-11
                agree=bool(max(-p,p-1)-1e-11<=g<=min((d-1)*p,1-p)+1.e-11)
                assert ev<-1e-11 or agree
                rows.append([d,name,k,err,p,g,ev,int(agree),int(ev>=-1e-11)])
            for j in range(20):
                ps=np.eye(d)
                basis=[(ps[0],ps[1]),(ps[0],ps[0]),
                       (np.ones(d)/np.sqrt(d),)*2,((ps[0]-ps[1])/np.sqrt(2),(ps[0]+ps[1])/np.sqrt(2))]
                weights=rg.dirichlet(np.ones(4))
                mat=np.zeros((d*d,d*d))
                ideal=np.array([[0.,0.],[1.,0.],[1/d,1-1/d],[.5,-.5]])
                for pr,(a,b) in zip(weights,basis):
                    joint=np.kron(a,b)
                    mat+=pr*twirl(np.outer(joint,joint),energies)
                P=populations(mat,d);sig=condition(mat,C,0.)
                p,g=np.trace(P),sig.sum().real-1
                err=max(abs(np.array([p,g])-weights@ideal))
                assert err<1.e-12
                coarse.append([d,name,j,p,g,err])
    print('inverse err',max(r[3]for r in rows),'coarse ambig but NPT',sum(r[-2]-r[-1]for r in rows))
    write("orient","d clock case err match visibility min_PT ambiguous_coarse ambiguous_full",rows)
    write("orient_convex","d clock case match visibility err",coarse)

def cycle_lp(P):
    d=len(P)
    Y=P/np.diag(P)[None,:]
    i,j=np.nonzero(1-np.eye(d))
    mat=(np.eye(d)[i]-np.eye(d)[j])
    b=np.log(Y[i,j])
    feasible=linprog(np.zeros(d),A_ub=mat,b_ub=b,bounds=(None,None),method='highs')
    # Minimum directed cycle mean via difference constraints with a common slack.
    gap=linprog(np.r_[np.zeros(d),-1],A_ub=np.c_[mat,np.ones(len(mat))],b_ub=b,
                bounds=(None,None),method='highs')
    assert gap.success
    return feasible.success,gap.x[-1],gap.x[:-1]

def saturated():
    rows=[]
    rg=np.random.default_rng(7744)
    for d in range(3,9):
        levels=2**np.arange(d)-1
        energy=((levels[-1]-levels)[:,None]+levels[None,:]).ravel()
        for k in range(30):
            if k<10:
                z=rg.random(d)
                P=np.exp(z[:,None]-z[None,:]+rg.random((d,d)))
            elif k<20:
                P=np.full((d,d),3.)
                for i in range(d):P[i,(i+1)%d]=.4
            else:P=np.exp(rg.normal(size=(d,d)))
            np.fill_diagonal(P,1.)
            P*=rg.uniform(.5,1.,size=d)[None,:]
            P/=P.sum()
            w=np.sqrt(np.diag(P))*np.exp(2j*pi*rg.random(d))
            R=middle(P,w)
            assert np.linalg.eigvalsh(R).min()>=-1e-11
            m=np.linalg.eigvalsh(pc(R,d)).min()
            sep,delta,u=cycle_lp(P)
            assert sep==(delta>=-1.e-9)
            err=''
            if sep:
                x=np.exp(u/2)
                y=w/x
                v=np.kron(x,y)
                prod=twirl(np.outer(v,v.conj()),energy)
                more=np.diag(R-prod)
                assert more.real.min()>-1.e-11
                err=abs(R-prod-np.diag(more)).max()
                assert err<1e-12 and m>=-1.e-11
            else:
                C=P/np.diag(P)[None,:]
                logC=np.log(C)
                for i in range(d):logC=np.minimum(logC,logC[:,i:i+1]+logC[i:i+1,:])
                assert np.min(logC)<-1.e-10
            rows.append([d,k,m,delta,int(sep),int(m>=-1e-11),err])
    write('cycles','d case min_PT min_log_cycle_mean separable PPT reconstruction_err',rows)
    print('PPT inseparable',sum(r[-2]-r[-3]for r in rows))

def family():
    rows=[]
    for t in [2.,2.5,3.,3.01,3.5,4.,4.01,4.5]:
        P=np.array([[2.,t,5.-t],[5.-t,2.,t],[t,5.-t,2.]])/21
        w=np.sqrt(np.diag(P))
        R=middle(P,w)
        pt=pc(R,3)
        val=np.linalg.eigvalsh(pt).min()
        sep,gap,_=cycle_lp(P)
        sig=condition(R,np.array([3,2,0]),0.)
        assert sep==(t<=3.) and (val>=-1.e-10)==(t<=4.)
        rows.append([t,np.diag(P).sum(),sig.sum().real-1.,val,gap,int(sep),
                     abs(sig-condition(pt,[0,1,3],0.)).max()])
    write('horodecki','alpha match visibility min_PT min_cycle_mean separable hist_err',rows)

if __name__=='__main__':check_inverse();saturated();family()
