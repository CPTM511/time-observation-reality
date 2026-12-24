"""Minimal UVFITS random-groups loader, specifically for Gourdji U28 May 2026. Does not run external software.
No file extraction to disk. RR and LL with valid weights only. Seconds times IF Hz give wavelengths.
"""
import tarfile, hashlib, io, ast, math
from pathlib import Path
import numpy as np
files=['efg-scan-ave.uvf','hijk-scan-ave.uvf','global_vlbi_170817.uvfits']
mas=math.pi/(180*3600000)
def member(key):
    blob=Path('gw_vlbi_full.tar.gz').read_bytes()
    assert len(blob)==4796447 and hashlib.md5(blob).hexdigest()=='7936326778ed3ad30f1506e4a79bd04a'
    with tarfile.open(fileobj=io.BytesIO(blob),mode='r:gz') as tar:
        nm='calibrated_vlbi_data/'+files[key]
        m=tar.getmember(nm)
        assert m.isfile() and m.size<40000000
        return tar.extractfile(m).read()
def header(b,pos):
    out={}
    assert pos%2880==0
    while pos<len(b):
        t=b[pos:pos+80].decode('ascii')
        pos+=80
        k=t[:8].strip()
        if k=='END':return out,(pos+2879)//2880*2880
        if t[8:10]=='= ':
            s=t[10:].strip()
            if s.startswith("'"):v=s[1:s.index("'",1)].strip()
            else:
                v=s.split('/')[0].strip()
                if v in ('T','F'):v=(v=='T')
                else:v=ast.literal_eval(v.replace('D','E'))
            out[k]=v
    raise ValueError("FITS header did not end")
def extension(b,pos):
    while pos<len(b):
        h,start=header(b,pos)
        assert h['XTENSION']=='BINTABLE' and h['BITPIX']==8
        length=h['NAXIS1']*h['NAXIS2']+h['PCOUNT']
        yield h,b[start:start+length]
        pos=start+(length+2879)//2880*2880
    assert pos==len(b)
def describe(b):
    h,start=header(b,0)
    n=h['GCOUNT']*(h['PCOUNT']+math.prod(h[f'NAXIS{i}'] for i in range(2,8)))
    s=start+((n*4+2879)//2880)*2880
    assert h['SIMPLE'] and h['GROUPS'] and h['BITPIX']==-32 and h['NAXIS']==7 and h['NAXIS1']==0
    return h,np.frombuffer(b,'>f4',n,start).astype(float).reshape((h['GCOUNT'],-1)),extension(b,s)
def columns(ex,b):
    return [(k,ex[f'TTYPE{k}'],ex[f'TFORM{k}']) for k in range(1,ex['TFIELDS']+1)]
if __name__=='__main__':
    for kk in range(3):
        h,x,ext=describe(member(kk))
        print(kk,x.shape,[(h[f'CTYPE{i}'],h[f'NAXIS{i}'],h[f'CRVAL{i}'],h[f'CDELT{i}']) for i in range(2,8)])
        print([h[f'PTYPE{i}']for i in range(1,h['PCOUNT']+1)],h['BUNIT'])
        for q,b in ext:
            print(q['EXTNAME'],q['NAXIS2'],q['NAXIS1'])
            if 'FQ' in q['EXTNAME']:print(columns(q,b))

def uv(key,loader=member):
    b=loader(key)
    h,x,ext=describe(b)
    fq,dat=next((f,b) for f,b in ext if f['EXTNAME']=='AIPS FQ')
    ng,n=x.shape
    np0=h['PCOUNT']
    na,ns,nch,nif=[h[f'NAXIS{i}']for i in range(2,6)]
    assert na==3 and ns>=2 and nch==1 and n==np0+nif*ns*3
    assert h['CRVAL3']==-1 and h['CDELT3']==-1 and h['CRPIX3']==h['CRPIX4']==1
    assert h.get('BSCALE',1)==1 and h.get('BZERO',0)==0
    assert fq['TFORM1']=='1J' and fq['TTYPE2']=='IF FREQ' and fq['TFORM2']==str(nif)+'D' and fq['NAXIS2']==1
    freq=h['CRVAL4']+np.frombuffer(dat,'>f8',nif,4)
    pars=[h[f'PTYPE{i}']for i in range(1,np0+1)]
    def parameter(p):
        ids=[i for i,s in enumerate(pars,1) if s.startswith(p)]
        assert ids
        return sum((x[:,i-1]*h.get(f'PSCAL{i}',1)+h.get(f'PZERO{i}',0)) for i in ids)
    U,V,W=[parameter(i) for i in ['UU','VV','WW']]
    day=parameter('DATE')
    bl=parameter('BASELINE')
    assert np.ptp(freq)<5e8 and len(freq)==nif
    a=x[:,np0:].reshape(ng,nif,ns,3)[:,:,:2]
    keep=(a[:,:,:,2]>0).all(2)&np.isfinite(a).all((2,3))
    row,band=np.nonzero(keep)
    b0=bl[row]
    sub=np.rint((b0-np.floor(b0))*100).astype(int)
    ab=b0.astype(int)
    i=ab//256;j=ab%256
    assert np.all(i!=j) and min(i)>0 and min(j)>0
    k=a[keep]
    y=(k[:,:,0]+1j*k[:,:,1])*1e6 # calibrated Jy to microJy
    w=k[:,:,2]
    K=np.column_stack((U[row],V[row]))*(freq[band]*mas*(2*math.pi))[:,None]
    ww=W[row]*freq[band]
    return dict(K=K,ww=ww,Y=y,W=w,n=ng,nif=nif,ns=ns,theta=(h['CRVAL6'],h['CRVAL7']),
       t=day[row],f=freq[band],i=i,j=j,band=band,sub=sub,row=row,sha=hashlib.sha256(b).hexdigest())

