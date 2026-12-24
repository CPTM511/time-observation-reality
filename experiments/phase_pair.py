"""Exact arithmetic check of the two-use joint null in T65 section 2.1.
All matrices below have Gaussian integer entries, every intermediate integer
is below 10^5 and represented exactly in Python complex numbers.
"""
import itertools,json
def mat(fun,n=4):return [[fun(i,j) for j in range(n)] for i in range(n)]
def flatten(M):return [i for r in M for i in r]
def star(M):return mat(lambda i,j:M[j][i].conjugate(),len(M))
def mul(A,B):return mat(lambda i,j:sum(a*b[j] for a,b in zip(A[i],B)),len(A))
def diag(x):return mat(lambda i,j:int(i==j)*x[i])
def perm(s):return mat(lambda i,j:int(s[i]==j))
def outer(z):return mat(lambda i,j:z[i]*z[j].conjugate(),len(z))
def kron(A,B):return mat(lambda i,j:A[i//4][j//4]*B[i%4][j%4],16)
def sumM(A,B,r=1,s=1):return mat(lambda i,j:r*A[i][j]+s*B[i][j],len(A))
def main():
    I=diag([1]*4)
    A=[[0,1,1,1],[1,0,1j,-1j],[1,-1j,0,1j],[1,1j,-1j,0]]
    assert star(A)==A and mul(A,A)==diag([3]*4)
    # Clock orientation may differ by vertex relabeling and diagonal phases.
    T=[[0,1j,-1j,1j],[-1j,0,-1j,-1j],[1j,1j,0,-1j],[-1j,1j,1j,0]]
    P0=[[0,-1j,1j,1],[1j,0,-1j,1],[-1j,1j,0,1],[1,1,1,0]]
    D0=diag([1j,-1j,-1j,1])
    assert mul(mul(D0,P0),star(D0))==T
    src=mul(sumM(I,A),perm([0,1,3,2]))
    action=[]
    for s in itertools.permutations(range(4)):
        S=perm(s)
        SAS=mul(mul(S,A),star(S))
        D=diag([1]+SAS[0][1:])
        B=mul(D,S)
        if mul(mul(B,A),star(B))==A:
            action.append(flatten(mul(B,src)))
    eq=[]
    for s in itertools.permutations(range(4)):
        S=perm(s)
        SAS=mul(mul(S,A),star(S))
        D=diag([1]+[SAS[0][j]*T[0][j].conjugate() for j in range(1,4)])
        B=mul(D,S)
        if mul(mul(B,A),star(B))==T:eq.append(s)
    assert len(eq)==len(action)==12
    assert all(x in (1,-1,1j,-1j) for z in action for x in z)
    nonproduct=[]
    for z in action:
        minors=[z[0]*z[4*a+b]-z[b]*z[4*a] for a in range(1,4) for b in range(1,4)]
        nonproduct.append(any(v!=0 for v in minors))
    assert all(nonproduct)
    total=mat(lambda i,j:0,16)
    for v in action:total=sumM(total,outer(v))
    rhs=sumM(sumM(kron(I,I),sumM(kron(A,I),kron(I,A)),12,6),kron(A,A),1,4)
    assert rhs==total
    # Independently, the single-copy threshold matrix is the uniform average of
    # four columns of I+A. Its off-diagonal coefficient is 1/2.
    assert mul(sumM(I,A),sumM(I,A))==sumM(I,A,4,2)
    return dict(type='independent exact check of the explicit construction in T65',
                signed_rotation_count=len(action),clock_gauge_count=len(eq),clock_first_perm=eq[0],
                all_256_entries_equal=True,nonproduct_count=sum(nonproduct),
                phase_matrix_nonzero_entries=sum(x!=0 for x in flatten(total)))
if __name__=='__main__':print(json.dumps(main(),indent=2))
