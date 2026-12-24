"""Published figure, no individual responses. All integer tables use one
video per item and one nominal trial per participant and direction."""
import numpy as np,csv,hashlib
from pathlib import Path
from math import log2
from scipy.special import ndtri
base=Path(__file__).resolve().parent
data=base/'data'
out=base/'results';out.mkdir(exist_ok=True)
assert hashlib.sha256((data/'aot_fig2.jpg').read_bytes()).hexdigest()=='021b4c616098f2d68b21ab049e76a6d232e685644c6a6b1e11ce8c2ffc333bc2'
A=np.loadtxt(data/'figure-2a.txt',int)[::-1]
assert A.shape==(11,11) and np.all(A>=0)
N=10
cells=[(i,j,int(A[j,i]))for i in range(11)for j in range(11)if A[j,i]]
M=sum(v for f,r,v in cells)
F=sum(f*v for f,r,v in cells)
R=sum(r*v for f,r,v in cells)
L=sum(max(f+r-N,0)*v for f,r,v in cells)
U=sum(min(f,r)*v for f,r,v in cells)
Jf=sum(v for f,r,v in cells if f==N)
Jr=sum(v for f,r,v in cells if r==N)
Jb=sum(v for f,r,v in cells if f==r==N)
def save(tag,fields,rows):
    hdr=fields.split();count=0
    with (out/(tag+'.csv')).open('w',encoding='utf8',newline='')as t:
        w=csv.writer(t,lineterminator='\n');w.writerow(hdr)
        for row in rows:
            assert len(row)==len(hdr),row
            w.writerow([format(x,'.13g')if isinstance(x,(float,np.floating))else x for x in row])
            count+=1
    print(tag,count,flush=True)
def entropy(x):
    return -sum(v*log2(v)for v in x if v>0)
def binary(x):return entropy([x,1-x])
def info(p,q):
    return binary((1+p-q)/2)-.5*(binary(p)+binary(q))
def check():
    assert M==360 and Jb==66 and sum(v for f,r,v in cells if f+r<=N)==63
    xgrid=np.repeat(np.arange(11),A.sum(axis=0))
    ygrid=np.repeat(np.arange(11),A.sum(axis=1))
    assert list(np.percentile(xgrid,[25,50,75]))==[9,10,10]
    assert list(np.percentile(ygrid,[25,50,75]))==[3,7,9]
    rows=[]
    # Ordinary nearest rounding including the boundary to allow either tie.
    for uf in range(91):
        for ur in range(91-uf):
            m=M*N
            if not 1975*2*m<=(2*m-uf-ur)*2000<=1977*2*m:continue
            p=F/(m-uf);q=R/(m-ur)
            if not (181*(m-uf)<=200*F<=183*(m-uf) and 121*(m-ur)<=200*R<=123*(m-ur)):continue
            z=ndtri(p)+ndtri(q);beta=(ndtri(p)-ndtri(q))/2
            rows.append([uf,ur,p,q,z,beta,int(1.65<=z<=1.75 and .485<=beta<=.495),info(p,q)])
    save('denominators','missingF missingR correctF correctR dprime bias also_matches_d_and_bias equal_prior_bits',rows)
    for cond in [0,1]:
        block=[row for row in rows if not cond or row[6]]
        if block:print('round',len(block),np.min(block,axis=0),np.max(block,axis=0))
    assert len(rows)
    print('panel',M,F,R,L,U,Jf,Jr,Jb)
    # Association and the entropy of the displayed table, not an estimate
    # of the population's mutual information corrected for estimation bias.
    p=F/(M*N);q=R/(M*N)
    print('descriptive',p,q,(p+q)/2,info(p,q))
    assert .5<=.5*(p+q)<=1
    print('bins',len(cells))
    save('counts','correct_F correct_R clips min_paired max_paired',[[x,y,v,max(0,x+y-N),min(x,y)]for x,y,v in cells])
if __name__=='__main__':check()
