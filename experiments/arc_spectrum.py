"""H. Compact spacetime examples, no observations.  High-frequency family only.
All arithmetic here is floating point except checked integer labels and selection rules.
"""
import json, math
import numpy as np
from scipy.fft import fft,rfft,irfft,next_fast_len
from itertools import combinations_with_replacement
from collections import defaultdict

B=1000
def spectrum(h,q):
    assert h>=1 and q>h+1 and q%2 and all(q%j for j in range(2,math.isqrt(q)+1))
    x=np.arange(1,q,dtype=np.int64)
    e=x.copy()
    R=h*q+1
    levels=np.zeros_like(x)
    window=np.ones(q-1)
    for j in range(h):
        levels+=R**j*e
        window*=1-np.cos(2*np.pi*e/q)
        e=e*x%q
    u=window*np.cos(2*np.pi*e/q)
    Z=float(u@u)
    v=math.ceil(2*(h+1)*math.sqrt(len(u))*max(levels))
    return levels, u/math.sqrt(Z), Z, v
def powers_at_order(k,L,a):
    # Energies at order k, padded FFT with two population parities and two amplitude parities.
    M=int(max(L))
    S=next_fast_len(k*M+1,real=True)
    def convol(w):
        A=np.zeros(S)
        A[L]=w
        return irfft(rfft(A)**k,n=S)[:k*M+1]
    P=convol(a*a)
    Q=convol(a*abs(a))
    A=convol(abs(a))
    C=convol(a)
    r1=P+Q
    r2=P-Q
    assert min(r1.min(),r2.min())>-1e-13
    DB=float(np.sum(np.sqrt(np.maximum(0,r1)*np.maximum(0,r2))))
    D=2**(-k)*float(np.sum((A+C)*(A-C)))
    K2=2*4**(-k)*float(np.sum(r1*r2))
    return dict(quantum=DB,cross_truncated=float(np.abs(Q).sum()),moment_delta=D,
        phase_norm=math.sqrt(max(K2,0.)),nonsigned_power=float(np.sum(P**2)),signed_power=float(np.sum(Q**2)),
        parity_min=float(min(r1.min(),r2.min())),mass_error=abs(float(P.sum())-1))
def multiset(k,L,a):
    # Small independent check, direct enumeration of unordered k-tuples, use no transforms.
    from math import factorial,prod,sqrt,fsum
    from collections import Counter
    blocks=defaultdict(lambda:[[],[],[],[]])
    for ids in combinations_with_replacement(range(len(L)),k):
        e=sum(int(L[i]) for i in ids)
        m=factorial(k)//prod(factorial(d) for d in Counter(ids).values())
        c=prod(float(a[i]) for i in ids)
        idx=int(c<0)
        blocks[e][idx].append(m*c*c)
        blocks[e][idx+2].append(m*abs(c))
    w=[tuple(map(fsum,r)) for r in blocks.values()]
    return dict(quantum=2*fsum(sqrt(u*v) for u,v,_,_ in w),moment_delta=4*2**(-k)*fsum(z*y for _,_,z,y in w),
            phase_norm=sqrt(8*4**(-k)*fsum(u*v for u,v,_,_ in w)),energies=len(w),common=sum(u*v>0 for u,v,_,_ in w))
def norms(L,a,h,pad):
    M=int(max(L))
    S=next_fast_len(pad*M)
    b=np.zeros(S,dtype=complex)
    b[L]=a
    z=np.abs(fft(b,overwrite_x=True))
    f=(1+z*z)/2
    mean_n=float(np.mean(f**h))
    mean_k=float(np.mean(f**(h+1)))
    # Upper gap for continuous max: center the frequencies before rotating to the max's real part.
    center=np.average(L,weights=abs(a))
    rem=0.5*(np.pi/S)**2*float(np.sum(abs(a)*(L-center)**2))
    assert abs(f.mean()-1)<2e-11
    return dict(pad=pad,grid=S,max_grid=float(z.max()),peak_gap=rem,mean_h=mean_n,mean_k=mean_k,
        entropy=float(np.mean(f*np.log(f))),second=float(np.mean(f**2)),phase_grid=2*np.pi*int(z.argmax())/S)
def model(h,q,checks=True,quick=False):
    L,a,Z,v=spectrum(h,q)
    k=h+1
    M=int(max(L))
    out=dict(h=h,q=q,m=q-1,M=M,speed=v,Z=Z,volume=(8*np.pi*B)**3*v/4,peak_pos=float(np.sum(abs(a))))
    out.update(powers_at_order(k,L,a))
    out['plus']=pl=norms(L,abs(a),h,8)
    out['minus']=mi=norms(L,a,h,12 if quick else 18)
    lim=0 if quick else 1000_000
    if checks and math.comb(q-2+k,k)<=lim:
        direct=multiset(k,L,a)
        out['direct']=direct
        for name in ['quantum','moment_delta','phase_norm']:
            err=abs(out[name]-direct[name])
            assert err<max(3e-7,1e-12*abs(direct[name])),(name,err)
        assert multiset(h,L,a)['quantum']==0
    if not quick:
        out['quadrature_check']=[abs(norms(L,b,h,11)['entropy']-d['entropy']) for b,d in [(abs(a),pl),(a,mi)]]
    close=math.sqrt(3)/(2*B)
    rem=mi['peak_gap']
    out['DR_interval']=[math.exp(-close/16)*((1+pl['max_grid']**2)/(1+(mi['max_grid']+rem)**2))**.25,
        math.exp(close/16)*((1+pl['max_grid']**2)/(1+mi['max_grid']**2))**.25]
    out['chain_ratio']=[math.exp(s*h*2*close)*pl['mean_k']/mi['mean_k'] for s in (-1,1)]
    out['coherent_tv_upper_for_local']=out['phase_norm']/2 if h>=2 else None
    if h==1:
        for block in [out]+([out['direct']] if 'direct' in out else []):
            block['formal_power_norm_only']=block.pop('phase_norm')
            block['phase_norm']=None
    assert abs(pl['max_grid']-out['peak_pos'])<1e-10
    assert abs(pl['mean_h']-mi['mean_h'])<1e-9
    assert abs(pl['mean_k']-mi['mean_k']-out['moment_delta'])<1e-8
    if h>=2:assert abs(pl['second']-1.25+.25*float(np.sum(a**4)))<1e-9
    return out
def main():
    rows=[]
    for h,qs in {1:[13,61,251,1021,4093],2:[13,31,61,127,251,509],3:[17,31,41]}.items():
        for q in qs:
            rows.append(model(h,q))
    return dict(B=B,scope="synthetic, no low anchors",rows=rows)
if __name__=='__main__':print(json.dumps(main(),ensure_ascii=False,indent=2))
