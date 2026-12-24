"""Simulate clock, path, control flag, 8 labels, reference and record carrier.
The two controls implement identical POVMs and the same two-window clock.
No postselection, no physical data. The last row uses a different controlled
implementation with the same POVM. The comparator is any iid phase mixture.
"""
import numpy as np
from math import sqrt,pi
from phase_family import X,Z,I,unit,gtest,qfun
from phase_windows import pro,margin
from phase_tests import design
from record_mark import direct,rt,rotation,theory,frame
import json
def inputs(s,rng):
    m=3
    V=theory(2,s)
    f=frame(rng,2)
    # each of 8 outcomes carries 3 output dimensions and a 2-dimensional flag
    qblocks=[];pblocks=[];errs=[]
    for z in f:
        A=direct(z)
        P=np.eye(m)+s*A;Q=np.eye(m)-s*A
        p=rt(P)/sqrt(8);q=rt(Q)/sqrt(8)
        minus=np.vstack((q,q*0));qblocks.append(minus)
        cs=[A@A+(np.eye(m)-A@A)*V['one'],
            rotation(z,V['sn'],V['cs']),np.eye(m)]
        pts=[]
        for k,C in enumerate(cs):
            B=s*(np.eye(m)-A@A) if k==0 else np.zeros_like(A)
            plus=np.vstack((C@p,B@p));pts.append(plus)
            errs.append(np.max(abs(plus.conj().T@plus-P/8)))
        pblocks.append(pts)
        errs.append(np.max(abs(minus.conj().T@minus-Q/8)))
    minus=np.vstack(qblocks);rows=[np.vstack(a) for a in zip(*pblocks)]
    assert max(errs)<1.e-13
    return m,V,minus,rows,max(errs)
def main():
    s=.8
    rng=np.random.default_rng(92855)
    m,V,minus,rows,e=inputs(s,rng)
    col,w,p,t=margin(V['joint'],1)
    path=np.linalg.eigh((I+col[0]*X+col[2]*Z)/2)[1][:,-1]
    P=pro(w,1)
    vals=[];ee=[]
    for key,U in zip(['one','joint','trace'],rows):
        # path entangled with record, traced out reference from a pure Bell input
        v=np.stack([path[0]*U,path[1]*minus])/sqrt(4*m)
        a=np.vstack([(unit(X,j*pi/2)@unit(Z,j*pi/4)@v.reshape(2,-1)).ravel() for j in range(4)])
        assert abs(np.linalg.norm(a)-1)<1.e-13
        S=a@a.conj().T
        rate=np.trace(P@S).real;g=V[key]
        pred=(1+w@qfun(g*col[0],0,col[2]))/2
        ee.append(abs(rate-pred))
        # Identical preparations except for the internal operation in the path marker.
        A=minus.conj().T@U
        if key!='trace':ee.append(np.max(abs(A-g*np.eye(m))))
        vals.append(dict(operation=key,g=g,clock_pass=rate,excess=rate-t,
            criterion=gtest(qfun(g*col[0],0,col[2])),
            eig_overlaps=np.linalg.eigvalsh(A).tolist()))
    assert max(ee)<1.e-13 and vals[0]['criterion']<0 and vals[1]['excess']>0 and vals[2]['excess']>0
    return dict(type='prospective circuit no sample data',s=s,label_count=8,povm_error=e,
        fixed_projector_direction=w.tolist(),initial_path=col.tolist(),maximum_error=max(ee),rows=vals,
        worst_phase=t,min_visibility=(2*t-1)/(2*p-1),ideal_binomial=design(p,t))
if __name__=='__main__':print(json.dumps(main(),indent=2))
