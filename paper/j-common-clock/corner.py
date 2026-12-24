"""A local time factor versus band-dependent dispersion. Ball and LP checks."""
from bridge import report,pi,root
from flint import arb, ctx, arb_mat
from scipy.optimize import linprog
from scipy.special import hyp2f1
from scipy.sparse import coo_matrix, vstack
import csv
import numpy as np
ctx.prec=202

def series(t):
    """Input is b*x. h_m = C(2m,m) C(4m,2m) / 64**m."""
    assert -1<t and t<1
    m=0
    s,v=arb(0),arb(1)
    y=t*t
    while True:
        s+=v
        v*=y*((4*m+1)*(4*m+3))/(16*(m+1)**2)
        m+=1
        tail=v/(1-y)
        if tail<arb('1e-38'):
            return s+arb(0,tail),m

def rigorous(a,b,c,d):
    (l,_),(p,_),(q,_),(r,m)=[series(arb(str(i))*arb(str(j))) for i in (a,b) for j in (c,d)]
    D=(r*l/(p*q)).log()
    miss=(D/4).tanh()
    assert miss.rad()<arb('1e-35')
    print('rectangle',a,b,c,d,'terms',m,'error',miss.str(16))
    return (m,D,miss,l,p,q,r)

def optimize(a,b,c,d):
    bvals=np.linspace(a,b,15)
    xvals=np.linspace(c,d,21)
    L=np.log(hyp2f1(.25,.75,1.,(bvals[:,None]*xvals[None,:])**2))
    m,n=L.shape
    i=np.repeat(np.arange(m),n);j=np.tile(np.arange(n),m)
    k=np.arange(m*n)
    X=coo_matrix((np.ones(2*m*n),(np.r_[k,k],np.r_[i,m+j])),(n*m,m+n)).tocsr()
    A=vstack([X,-X]).toarray()
    res=linprog(np.r_[np.zeros(m+n),1],A_ub=np.c_[A,-np.ones(2*n*m)],
                b_ub=np.r_[L.ravel(),-L.ravel()],bounds=(None,None),
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert res.success
    Lhat=(L[:,[0]]+L[:,[-1]]+L[[0],:]+L[[-1],:])/2-L[[0,-1]][:,[0,-1]].mean()
    rho=np.max(abs(Lhat-L))
    x=np.max(abs(np.exp(Lhat-L)/np.cosh(rho)-1))
    assert abs(rho-res.fun)<2e-10
    return res.fun,x

def dets():
    rows=[]
    for n in range(2,10):
        ctx.prec=400
        M=arb_mat(n,n)
        for i in range(n):
            for j in range(n):
                M[i,j]=series((arb(i+1)/n)*(arb(j+1)/(n+1)))[0]
        det=M.det()
        assert det>0,det
        rows.append([n,det.str(8),det.log().str(8)])
    report('minors','order det logdet',rows)
    
def packet_four():
    with open(root/'packets.csv',encoding='utf-8') as f:rows=list(csv.DictReader(f))
    u={(int(r['N']),float(r['u']),float(r['x'])):float(r['ratio']) for r in rows}
    ans=[]
    for n in sorted({t[0] for t in u}):
        for x in [.3,.6,.8,.9,.96,.99]:
            a,b,c,d=[u[n,j,k]for j in [.25,.5] for k in [0.,x]]
            miss=np.tanh(abs(np.log(a*d/(b*c)))/4)
            ans.append([n,x,a,b,c,d,miss])
    report('finite_four','N x ratio_q0 ratio_qx ratio_c0 ratio_cx error',ans)

def run():
    rows=[]
    for a,b,c,d in [(.75,1,0,x)for x in (.01,.1,.3,.6,.8,.9,.96,.99,.999)]+[
            (.75,1,.3,.9),(.25,.75,0,.9),(.25,1,0,.99),(.5,.9,.5,.92)]:
        m,D,miss,l,p,q,r=rigorous(a,b,c,d)
        opt,w=optimize(a,b,c,d)
        assert abs(opt-float(D)/4)<2e-10 and abs(w-float(miss))<1e-12
        rows.append([a,b,c,d,m,D.str(22),miss.str(22),opt,w,*[p.str(18)for p in(l,p,q,r)]])
    report('corners','b_lo b_hi x_lo x_hi terms delta_ball error_ball LP_log direct_error F00 F01 F10 F11',rows)
    packet_four()
    dets()
if __name__=='__main__':run()
