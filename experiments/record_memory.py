"""Trusted output versus one later question. All probes synthetic.
Directly check tight rank/visibility witnesses on the first 4 and 5 axes;
exercise arbitrary ambient Clifford sizes and arbitrary rank-three operators.
"""
import numpy as np
import itertools,json
from math import sqrt,pi
from record_compress_probe import spin,I,X,Y,Z
def grades(d):
    G=np.array([np.kron(Z,I),np.kron(X,I),np.kron(Y,Z),np.kron(Y,X),np.kron(Y,Y)])
    return G[:d]
def sq(A):return np.linalg.norm(A)**2
def value(h,k):
    # linear support of the achievable positive-axis lower guarantees
    l=np.zeros(5);l[:len(h)]=np.sort(h)[::-1]
    return float([0,l[0],sum(l[:3]),l[0]+np.hypot(l[1]+l[2],l[3]+l[4]),sum(l)][k])
def witness(k,l):
    y=np.zeros(5);y[:len(l)]=l
    x=y[1]+y[2];z=y[3]+y[4]
    u=np.hypot(x,z)
    return [None,np.diag([1,0,0,0]),np.diag([1,0,1,0])/sqrt(2),
        np.diag([1,0,x/u,z/u])/sqrt(2),np.eye(4)/2][k]
def flip(G):
    U=[np.eye(4)]
    for g in G:
        U+=[g@a for a in U]
    return np.array(U)
def twirl(G,V):
    m=G.shape[-1]
    U=flip(G)
    ops=(U@V@U.conj().transpose(0,2,1))*sqrt(m/len(U))
    def trans(x):
        return np.sum(ops.conj().transpose(0,2,1)@x@ops,axis=0)
    h=np.array([np.trace(g@trans(g)).real/m for g in G])
    res=max(np.max(abs(trans(np.eye(m))-np.eye(m))),max(np.max(abs(trans(g)-x*g)) for x,g in zip(h,G)))
    return h,res
def mix_cycle(H):
    # Also check equalization at uniform weights using proper spatial permutations.
    d=len(H)
    U=np.eye(4)
    for i in range(d-1):
        A=(np.eye(4)-H[i]@H[i+1])/sqrt(2)
        U=A@U
    act=np.array([[(np.trace(g@U@f@U.conj().T)/4).real for f in H] for g in H])
    assert np.max(abs(np.linalg.matrix_power(abs(act),d)-np.eye(d)))<1e-12
    assert np.max(abs(sum(np.linalg.matrix_power(abs(act),i) for i in range(d))-np.ones((d,d))))<1e-12
def sharp(G,rng):
    d=len(G);rows=[];errors=[]
    mix_cycle(G)
    for k in (1,2,3,4):
        for i in range(41):
            l=np.ones(d) if not i else np.sort(rng.random(d))[::-1]
            v=witness(k,l)
            assert np.linalg.matrix_rank(v)<=k
            out,e=twirl(G,v)
            errors+=[e,abs(l@out-value(l,k))]
            if not i:rows.append(dict(k=k,axes=out.tolist(),uniform=np.mean(out),
                  probability=(1+np.mean(out))/2))
    assert max(errors)<1e-12
    return dict(achieved=rows,tests=len(errors)//2,error=max(errors))
def verify(rng):
    err=0;slack=10;count=0
    arr=np.array([[1,1,1,1,1],[1,2,3,3,3],[1,2,3,4,5],[2,4,6,6,6],
                    [2,4,6,7,8],[3,5,7,9,11]],float)
    for D in [3,4,5,6,7,9]:
        H=spin(D)
        if H.shape[-1]==2:
            H=np.array([np.kron(I,q) for q in H])
        m=H.shape[-1]
        def random():
            w=rng.normal(size=(m,3))+1j*rng.normal(size=(m,3))
            return np.linalg.qr(w)[0]
        for z in range(320):
            perm=np.linalg.qr(rng.normal(size=(D,D)))[0]
            d=min(5,D);G=np.einsum('ij,jkl->ikl',perm[:d],H)
            q=random();r=random()
            l=np.sort(rng.random(d))[::-1]
            cut=q.conj().T@G@q
            pref=np.cumsum([np.sum(abs(cut[:,:i,:j])**2,axis=(1,2)) for i in [1,2,3] for j in range(i,4)],axis=1)
            assert np.max(pref-arr[:,:d])<1.e-12
            # Exact operational quantity for left and right subspaces possibly different
            for k in [1,2,3]:
                x=rng.random(k);x/=np.linalg.norm(x)
                A=(q[:,:k]*x)@r[:,:k].conj().T
                z=np.array([np.trace(g@A.conj().T@g@A).real for g in G])
                gap=value(l,k)-l@abs(z)
                assert gap>-1.e-11
                slack=min(slack,gap)
                R=(q[:,:k]*x)@q[:,:k].conj().T
                f=[];norm=[]
                for h in H:
                    f.append(np.trace(h@R@h@R).real)
                    norm.append(np.linalg.svd(R@h@R,compute_uv=False).sum())
                err=max(err,np.max(np.array(norm)**2-f))
                assert sum(f)<=min(2*k-1,k+1)+1e-12
                count+=1
    assert err<1e-11
    return dict(tests=count,min_positive_slack=slack,late_norm_error=err)
def late(d):
    H=spin(d);m=len(H[0]);j=np.arange(d)
    U=np.ones((1,d))/sqrt(d)
    rows=[]
    for k in [1,2]:
        axes=U if k==1 else np.vstack((U,sqrt(2/d)*np.cos(2*pi*j/d),sqrt(2/d)*np.sin(2*pi*j/d)))
        G=np.einsum('ij,jkl->ikl',axes,H)
        # For 3 generators split along central parity. Then use an additional
        # commuting diagonal to resolve the multiplicities into 2D blocks.
        A=np.eye(m)
        blocks=[]
        if k==1:
            ev,V=np.linalg.eigh(G[0])
            blocks=[V[:,h:h+1] for h in range(m)]
        else:
            C=1j*G[0]@G[1]@G[2]
            for sign in (-1,1):
                P=(A+sign*C)@(A+G[0])/4
                lam,V=np.linalg.eigh(P)
                for y in V[:,lam>.5].T:
                    blocks.append(np.stack((y,G[1]@y),axis=1))
        assert max(v.shape[1] for v in blocks)<=k
        err=float(np.max(abs(sum(v@v.conj().T for v in blocks)-A)))
        val=np.array([sum(np.linalg.svd(v.conj().T@g@v,compute_uv=False).sum() for v in blocks)/m for g in H])
        proj=sum(np.trace(g@sum((v@v.conj().T)@g@(v@v.conj().T) for v in blocks)).real/m for g in H)
        assert err<1.e-12 and max(abs(val-sqrt((2*k-1)/d)))<1.e-12 and abs(proj-(2*k-1))<1.e-12
        rows.append(dict(d=d,k=k,blocks=len(blocks),late=float(val.mean()),return_state=proj/d,error=err))
    return rows
def main():
    rng=np.random.default_rng(319821)
    return dict(kind='synthetic',seed=319821,uniform={j:sharp(grades(j),rng) for j in [4,5]},
              crossed=verify(rng),late=[r for d in [3,4,5,6,8,9,10] for r in late(d)])
if __name__=='__main__':print(json.dumps(main(),indent=2))
