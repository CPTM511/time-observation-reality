"""Outward verification from a direct 78-state generator. All decimal inputs below are exact targets."""
from flint import arb as R, arb_mat as mat, ctx
from itertools import product
import json
ctx.prec=168
S=range(3)
IND=list(product(S,repeat=3))
PAR=[('0','0.464 0.701 0.117 0.65 0.176 0.249 0.742',7130),('.0005','0.456 0.697 0.116 0.651 0.239 0.185 0.740',12355),('.001','0.449 0.694 0.115 0.651 0.359 0.126 0.739',25052),('.002','0.435 0.688 0.1133 0.6513 1.085 0.0305 0.729',283248)]
def generate():
    N=24;p=R('.65');n=R('.01');m=p
    pi=[p/2,1-p,p/2]
    P=[[pi[j]*(1+m*((i-1)*(j-1))/p+n*(abs(i-1)-p)*(abs(j-1)-p)/(p*(1-p)))for j in S] for i in S]
    assert all(v>0 for a in P for v in a)
    state=list(product(range(N+2),S))
    w=[pi[i]*(R('.04')if a<N else R('.02'))for a,i in state]
    assert 1 in sum(w)
    A=mat(len(w),len(w))
    for u,(a,i)in enumerate(state):
        for v,(b,j)in enumerate(state):
            q=w[v]/1000
            if b<N and a<N and ((b-a)%N)in [1,N-1]:
                d=R(1200 if (b-a)%N==1 else 24)/49
                q+=d*(P[i][j]if abs(b-a)>1 else int(i==j))
            if a==b==N:q+=6*pi[j]
            A[u,v]=q
        A[u,u]-=sum(A[u,v]for v in range(len(w)))
    entropy=R(0)
    for i in range(len(w)):
        for j in range(len(w)):
            if i!=j:
                x=w[i]*A[i,j];y=w[j]*A[j,i]
                entropy+=x*(x/y).log()
    T=A.exp()
    E=mat([[int(i==j)for j in S]for a,i in state])
    L=mat([[w[u]*E[u,j]for u in range(len(w))]for j in S])*T
    H=T*E
    q={(i,j,k):sum(L[i,u]*H[u,k]for u,(_,b)in enumerate(state)if b==j)for i,j,k in IND}
    assert 1 in sum(q.values()) and min(q.values())>0
    # sign symmetry ensures equal outer rows and columns of center slice
    fac=[]
    for j in S:
        d=2 if j==1 else 3
        B=[[q[i,j,k]for k in range(d)]for i in range(d)]
        for a in range(d):
            assert B[a][a]>0
            for i in range(a+1,d):
                assert B[i][a]>0
            for i in range(a+1,d):
                for k in range(a+1,d):
                    B[i][k]-=B[i][a]*B[a][k]/B[a][a]
        fac.append([str(B[k][k])for k in range(d)])
    return q,entropy,fac
def controls(q):
    out=[]
    for eps,pars,N in PAR:
        e=R(eps)
        t,m,n,p,x,y,b=map(R,pars.split())
        c=(1-t)*n**t;d=t*n**(t-1);f=c+d-1
        a=(2-t)*m**(t-1);u=(1-t)*m**(t-2)
        def H(z,j,k):
            e=x*abs(j)+(1-x)*R(abs(z)+abs(k))/2
            return a*j*(z+k)/2-u*z*k-c*e-d*abs(j)*(abs(z)+abs(k))/2+f*(2*p*e-p*p)
        h={g:H(*(a-1 for a in g))for g in IND}
        def span(v):
            l=r=v[IND[0]]
            for a in v.values():
                l=l.min(a);r=r.max(a)
            return l,r
        lo,hi=span(h)
        s=y/(-lo);d0=hi-lo
        ratio={g:(1+s*h[g])/(1+s*d0*e)for g in IND}
        assert min(ratio.values())>0
        inc={g:ratio[g]**(-b)for g in IND}
        D,C=span(inc)
        mass=sum(q[g]*inc[g]for g in IND)+e*(C-D)
        prob=R(20)**b*mass**N
        assert prob<R('.20') and prob/mass>R('.20')
        growth=sum(q[g]*ratio[g].log()for g in IND)
        out.append(dict(eps=eps,pars=pars,mean=str(sum(q[g]*h[g]for g in IND)),start=str(lo),end=str(hi),slope=str(s),tau=str(b),growth=str(growth),mass=str(mass),N=N,beta_bound=str(prob)))
    return out
def main():
    q,entropy,fac=generate()
    p=sum(abs(j-1)*q[i,j,k]for i,j,k in IND)
    a=sum((i-1)*(j-1)*q[i,j,k]for i,j,k in IND)
    b=sum((i-1)*(k-1)*q[i,j,k]for i,j,k in IND)
    w=sum(abs(i-1)*abs(j-1)*q[i,j,k]for i,j,k in IND)
    g=sum(abs(i-1)*abs(k-1)*q[i,j,k]for i,j,k in IND)
    signed=(a/p,b/p);absvals=((w-p*p)/(p-p*p),(g-p*p)/(p-p*p))
    for m,n in (signed,absvals):assert m**2<n<m
    gap=(a**3/b).sqrt()-p*p-((p-p*p)*(w-p*p)).sqrt()
    assert gap>R('.02142')
    trial={}
    for dd in ['.001','.002','.003','.004']:
        d=R(dd);x=p-d
        # for x >= 1/2, x-x^2 and w-x^2 both decrease. combine intervals conservatively.
        mar=((a-d)**3/(b+d)).sqrt()-(p+d)**2-((x-x*x)*(w+d-x*x)).sqrt()
        trial[dd]=str(mar)
    return dict(moments=list(map(str,[p,a,b,w,g])),entropy=str(entropy),LDL=fac,design=controls(q),triple=[str(q[t])for t in IND],gap=str(gap),robust_margins=trial)
if __name__=='__main__': print(json.dumps(main()))
