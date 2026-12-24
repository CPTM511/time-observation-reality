"""Descriptive channel at displayed bins. No participant records, no
thermodynamic conversion and no inference of population KL from zero cells."""
import panel as v
from envelope import *
from math import sqrt
def pooled():
    p=F(v.F,v.M*v.N);q=1-F(v.R,v.M*v.N)
    stats=[];rest=[]
    # The second case enlarges the data uncertainty by up to 90 nominal
    # trials (shared budget), irrespective of ordinary no-response rules.
    for tag,delta in [('grid',Z),('edits90',F(90,v.M*v.N)),('balanced',(p+q-1)/2)]:
        if tag=='balanced':u=p-delta;z=q-delta
        else:u=p-delta;z=q
        curve=sym(simple(u,z))
        for eta in [Z,F(1,40),F(1,20),F(1,10),F(1,5),F(2,5),F(1,2),F(3,5)]:
            B=residual(curve,eta)
            D=atoms(B,1-eta)
            t,j,k=moments(D)
            J=v.info(float(u),1-float(z))
            dist=max(Z,u-z-eta)
            a=1-abs(u+z-1)-eta
            r=dist/a if dist else Z
            assert abs(t-float(dist))<1e-12
            H=0 if not r else float(a)*(1-v.binary(float(1+r)/2))
            K=0 if not r else float(2*dist)*atanh(float(r))
            assert abs(H-j)<1.e-12 and abs(K-k)<1.e-12
            stats.append([tag,float(u),float(z),float(eta),J,t,j,k,j/float(1-eta),k/float(1-eta)])
        print(tag,stats[-8],stats[-5])
        for x,m in atoms(curve).items():
            rest.append([tag,str(x),str(m),float(x),float(m)])
    v.save('bias','case p q eta output_bits clean_tv_mass clean_bits_mass clean_KL_mass per_clean_bit per_clean_KL',stats)
    v.save('minimal','case rational_position rational_weight abs_position weight',rest)
def rows_for_clips():
    weights=[F(c,v.M)for f,r,c in v.cells]
    rows=[];trim=[];measure=[]
    for scale in [Z,F(1,10),F(1,2),O]:
        curves=[sym(simple((x+scale)/(10+2*scale),(10-y+scale)/(10+2*scale))) for x,y,c in v.cells]
        for eta in [Z,F(1,40),F(1,10),F(2,5),F(9,20),F(1,2),F(3,5)]:
            B,t,amounts=optimal(weights,curves,eta)
            A=atoms(B,1-eta)
            equiv=combine(weights,[residual(H,eta)for H in curves])
            G=atoms(equiv,1-eta)
            d,j,k=moments(A);d0,j0,k0=moments(G)
            assert d<=d0+1e-10 and j<=j0+1e-10 and k<=k0+1e-10
            rows.append([float(scale),float(eta),float(t),float(singular(B)),d,j,k,d0,j0,k0])
            for x,m in A.items():measure.append([float(scale),float(eta),str(x),str(m),float(x),float(m)])
            for (x,y,c),z in zip(v.cells,amounts):trim.append([float(scale),float(eta),x,y,c,float(z)])
            if eta in (0,F(9,20)):print('strata',rows[-1])
    v.save('strata','pseudo eta t singular tv bits KL tv_same bits_same KL_same',rows)
    v.save('allocation','pseudo eta f r n allocated',trim)
    v.save('stratum_law','pseudo eta rational_t rational_mass t mass',measure)
def run():
    pooled()
    rows_for_clips()
if __name__=='__main__':run()
