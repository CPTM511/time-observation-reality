"""Independent extraction using fixed byte offsets and direct pair differences.
No reliance on cc_load, cc_shapes, scipy or the primary regression implementation.
"""
from pathlib import Path
from itertools import combinations
from math import fsum,sqrt,exp,log,lgamma
import json,struct
root=Path(__file__).resolve().parent
def cards(b,i):
    length=[]
    for j in range(i,len(b),80):
        line=b[j:j+80].decode('ascii')
        if line.startswith('END     '):return (j//2880+1)*2880,dict(length)
        if line[8:10]=='= ':length.append((line[:8].strip(),line[10:].split('/')[0].strip(" '")))
def get(b,kind):
    pos=next(k for k in range(2880,len(b),2880) if b[k:k+8]==b'XTENSION' and cards(b,k)[1]['EXTNAME']==kind)
    start,t=cards(b,pos)
    hlen=int(t['TFORM1'][:-1])
    assert int(t['NAXIS1'])== hlen+(48 if kind=='METADATA' else 128)
    assert t['TFORM1'] in ['55A','56A','58A']
    if kind=='METADATA':assert t['TTYPE5']=='z1' and t['TTYPE6']=='dz1'
    else:assert tuple(t['TTYPE'+str(i)] for i in [2,3,4,5,17])==('t','dt_low','dt_up','dt','valid')
    out={}
    for j in range(int(t['NAXIS2'])):
        m=start+j*int(t['NAXIS1'])
        key=b[m:m+hlen]
        m+=hlen
        if kind=='METADATA':out[key]=struct.unpack_from('>dd',b,m+24)
        elif struct.unpack_from('>q',b,m+120)[0]>0:
            x,l,h,w=struct.unpack_from('>dddd',b,m)
            assert abs(l+h-w)<1e-14 and x>0 and w>0
            out[key]=(x,w)
    return out
def sums(b):
    z=get(b,'METADATA');age=get(b,'TMJ')
    arr=[]
    for k,(x,v) in age.items():
        r,h=z[k]
        if 50*h<r and h<.01 and x>5*v and v<1.:arr.append((r,x,v**-2))
    P=fsum(v for r,x,v in arr)
    def f(a,b):
        return fsum(u[2]*v[2]*(u[a]-v[a])*(u[b]-v[b]) for u,v in combinations(arr,2))/P if P else 0.
    return len(arr),f(0,0),f(1,1),-f(0,1)
def lower(n,x):
    # series for normalized incomplete gamma, positive terms
    a=n*.5;y=x*.5
    z=exp(a*log(y)-y-lgamma(a+1))
    p=z
    j=0
    while z>=p*1.e-15:
        j+=1;z*=y/(a+j);p+=z
    return p
def main():
    data=json.loads((root/'cc_shapes.json').read_text())['configs']
    out={};peak=0.
    for key,x in data.items():
        files=sorted((root/'ccraw').glob('vd*_'+key+'.fits'))
        assert len(files)==5
        stats=[sums(w.read_bytes()) for w in files]
        trials={}
        for name,v in x.items():
            if 'sigma' not in v:continue
            g=[stats[i] for i in v['group_ids']]
            t,s,h,c=map(sum,zip(*g))
            m=c/s
            cost=h-c*m
            assert t==v['n']
            peak=max(peak,abs(m-v['slope']),abs(cost-v['linear_chi']),abs(1/sqrt(s)-v['sigma']))
            if name in ['all','lo','hi']:trials[name]=dict(n=t,df=t-len(g)-1,age_slope=m,error=1/sqrt(s),cost=cost)
        out[key]=trials
    assert peak<1e-10
    a=out['SN150_ALVAREZ_PLANCK']['all']
    return dict(agreements=peak,checked_files=25,results=out,lower_tails=[lower(a['df'],a['cost']*k) for k in [1,4]])
if __name__=='__main__':print(json.dumps(main(),indent=2))
