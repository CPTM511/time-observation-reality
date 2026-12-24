"""Joint guessing versus interference of record labels, verified on pure
and mixed-state purifications. All filters compare linear functions of bits."""
from histories import *
from scipy.linalg import hadamard
from scipy.special import entr
def entropy(x):
    return entr(np.maximum(0,x)).sum()/np.log(2)
def S(R):
    return entropy(np.linalg.eigvalsh(R))
def tags(n,targets):
    t=np.zeros(2**n,dtype=int)
    for a in targets:
        t=2*t+np.array([(i&a).bit_count()%2 for i in range(2**n)])
    return t
def subspace(n,masks):
    T=[0]
    for a in masks:
        assert a not in T
        T+=[a^j for j in T]
    return np.array(T)
def classes(n,T):
    unseen=set(range(2**n))
    R=[]
    while unseen:
        x=min(unseen)
        R.append(T^x)
        unseen-=set(R[-1])
    return np.array(R)
def verify(E,targets,POVM):
    # Input E has one column per computational amplitude, one row per
    # environmental basis state. The environment is the entire purifier.
    m=E.shape[1];n=m.bit_length()-1
    w=(abs(E)**2).sum(axis=0)
    B=hadamard(m)/np.sqrt(m)
    F=E@B
    L=subspace(n,targets)
    C=classes(n,L)
    t=tags(n,targets)
    lx=len(L)
    labels=[np.where(t==i)[0]for i in range(lx)]
    summ=0.;post=0.;messages=[]
    assert np.linalg.norm(sum(POVM)-np.eye(len(E)))<1e-11
    for a,q in zip(labels,POVM):
        assert min(np.linalg.eigvalsh(q))>-1.e-12
        Z=F[:,a]@F[:,a].conj().T
        p=np.trace(Z).real
        summ+=np.trace(q@Z).real
        post+=p*S(Z/p);messages.append(p)
    h=entropy(messages)
    chi=S(E@E.conj().T)-post
    H=h-chi
    pred=(np.sum(np.sqrt(w[C]),axis=1)**2).sum()/lx
    bound=entropy(w)-entropy(w[C].sum(1))
    assert summ<=pred+1.e-11
    assert H>=len(targets)-bound-1e-10
    # Another implementation using classical error labels.
    p=abs(B@np.sqrt(w))**2
    assert abs(pred-p[t==0].sum())<1e-12
    return [summ,pred,chi,bound,H,len(targets)-bound,h]
def trials():
    rng=np.random.default_rng(28183)
    data=[];fit=0
    for n in range(1,7):
        m=2**n;W=hadamard(m)/np.sqrt(m)
        for trial in range(4):
            s=rng.gamma(.33,size=m);s/=s.sum()
            a=rng.standard_normal((m,m))+1j*rng.standard_normal((m,m))
            a=a/np.linalg.norm(a,axis=0)*np.sqrt(s)
            R=np.linalg.qr(rng.standard_normal((m,m))+1j*rng.standard_normal((m,m)))[0]
            for k in range(1,n+1):
                targets=[]
                for h in rng.permutation(np.arange(1,m)):
                    if h not in subspace(n,targets):targets.append(h)
                    if len(targets)==k:break
                idx=tags(n,targets)
                def readout(B):
                    return [B[:,idx==h]@B[:,idx==h].conj().T for h in range(2**k)]
                for z,P,E in [('test',readout(R),a),('sharp',readout(W),np.diag(np.sqrt(s)))]:
                    r=verify(E,targets,P)
                    data.append([n,k,trial,z,'-'.join(map(str,targets)),*r])
                    if z=='sharp':
                        err=max(abs(r[0]-r[1]),abs(r[2]-r[3]),abs(r[4]-r[5]))
                        fit=max(fit,err)
                        assert err<2e-10
    print('worst equality',fit)
    table('functions','bits output_size trial model masks success upper chi max_chi conditional min_conditional entropy',data)
def examples():
    # Recording the unordered pair {x,complement(x)} plus a binary marker
    # of adjustable real overlap q. A single POVM reads the pair and makes
    # the best binary decision. Interference at all lower orders is zero.
    rows=[]
    for k in range(1,8):
        h=2**k
        for vis in [0,.15,.5,.71,.8,.95,.99,1]:
            a=np.sqrt((1+np.sqrt(1-vis**2))/2)
            b=np.sqrt((1-np.sqrt(1-vis**2))/2)
            M=np.eye(h)*a+np.fliplr(np.eye(h))*b
            G=M.T@M/h
            C=np.diag(1j**np.array([j.bit_count()for j in range(h)]))
            T=C@G@C.conj().T
            y=np.trace(T@tensor([Y]*k)).real
            assert abs(y-vis)<1e-12
            agree=np.diag(M)**2
            post=entropy([a*a,b*b])
            assert abs((2*agree.mean()-1)**2+y**2-1)<1e-12
            assert abs(S(G)-(k-1+entropy([(1+vis)/2,(1-vis)/2])))<1e-10
            rows.append([k,vis,y,agree.mean(),k-post,S(G)])
    table('record_cost','slots overlap contrast whole_success classical_information holevo',rows)
if __name__=='__main__':trials();examples()
