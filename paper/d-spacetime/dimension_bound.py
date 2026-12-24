"""Finite-size dimension certificates. All decisions in Arb ball arithmetic.
Use lattice_entropy.py before running. The only inputs are enclosures of S(n).
"""
from flint import arb as A,ctx
from pathlib import Path
from csv import writer
ctx.prec=165
folder=Path(__file__).parent/'results'
def check(t,desc):
    if not t:
        raise ArithmeticError(desc)
def read_data():
    s=[A(0)]
    for line in (folder/'block.tsv').read_text().splitlines():
        n,b=line.split('\t')
        check(int(n)==len(s),('row',n))
        s.append(A(b))
    return s
def failed(M):
    # congruence by elimination, including a 2 x 2 indefinite first pivot
    B=[[M[i][j]-(M[i][0]*M[1][j]+M[i][1]*M[0][j])/M[0][1]
        for j in range(2,len(M))]for i in range(2,len(M))]
    pos=neg=1
    for i in range(len(B)):
        x=B[i][i]
        check(x>0 or x<0,'indeterminate pivot')
        if x>0:pos+=1
        else:neg+=1
        for j in range(i+1,len(B)):
            q=B[j][i]/x
            for h in range(i+1,len(B)):B[j][h]-=q*B[i][h]
    return pos,neg,x
def highest(values):
    it=iter(values)
    m=next(it)
    for v in it:m=m.max(v)
    return m
def main():
    s=read_data()
    K=len(s)-1
    check(K==256,'horizon')
    derivative=[v-u for u,v in zip(s,s[1:])]
    check(all(t>0 for t in derivative),'increasing')
    check(all(u>v for u,v in zip(derivative,derivative[1:])),'concavity')
    g=A(1)/10
    c=A(779760563685)/10000000000
    f=[A(0)]+[(6*t).exp()/c for t in s[1:]]
    r=[A(0)]+[f[j]-j*j+g for j in range(1,K+1)]
    def bound(step,length):
        return 2*sum(highest(abs(t) for t in r[j:min(j+step,length+1)])
                     for j in range(step,length+1,step))
    # Uniform over any subset with pairs >=4. No monotonicity of residuals used.
    check(bound(4,K)<A('0.078171'),'spacing 4')
    with (folder/'certificate.tsv').open('w',encoding='utf-8',newline='') as stream:
        w=writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(['min_gap','span_max','grid_p','R_row_upper_enclosure',
                    'max_abs_S_error_vs_line','tolerance_versus_rank_drop'])
        for k in [1,2,3,4,5,6,8,12,16,24,32,48,64]:
            for n in sorted(set([4*k,min(8*k,K),min(16*k,K),min(32*k,K),K])):
                u=bound(k,n)
                delta=highest(abs(s[j]-c.log()/6-A(j).log()/3) for j in range(k,n+1))
                margin=g-u
                # Convexity of z -> sum (x_i-z)^2 and minimum spacing give the
                # stated worst row on a grid ending at an end-point, or bound
                # on a nonuniform set of span <=n.
                row=sum((n-i*k)**2 for i in range(n//k))
                check(all(f[j]<j*j for j in range(k,n+1)),'scale')
                tol=(1+margin/row).log()/6 if margin>0 else None
                w.writerow([k,n,n//k+1,u.str(13),delta.str(13),tol.str(13) if tol is not None else ''])
                if k==4 and n in (16,256):print(k,n,u.str(10),delta.str(10),tol.str(10))
    with (folder/'failures.tsv').open('w',encoding='utf-8',newline='') as stream:
        w=writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(['gap','p','positive','negative','final_pivot'])
        for k,p in [(1,17),(2,11),(3,18)]:
            for q in (p-1,p):
                M=[[f[abs(i-j)*k]for j in range(q)]for i in range(q)]
                pos,neg,v=failed(M)
                check(neg==2+(q==p),'inertia failure at '+str((k,q)))
                w.writerow([k,q,pos,neg,v.str(12)])
                print(k,q,pos,neg,v.str(9))
    check(f[4]>0,'sanity')
if __name__=='__main__':main()
