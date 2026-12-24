"""Read only the two named binary tables used in the DR1 age sensitivity study.
This is a narrow reader for the verified public files, not a general FITS reader.
"""
from pathlib import Path
import json,struct,re,hashlib,csv
root=Path(__file__).resolve().parent
db=json.loads((root/'ccfiles.json').read_text())
def read_head(b,start):
    vals={}
    for p in range(start,len(b),80):
        line=b[p:p+80].decode('ascii');k=line[:8].strip()
        if k=="END":return ((p+80+2879)//2880)*2880,vals
        if line[8:10]=='= ':
            assert k not in vals
            vals[k]=line[10:].split('/')[0].strip(" '")
    raise ValueError("incomplete header")
def source(spec):
    name=spec['path'].split('/')[-1].split('_TMJ_custom250924b_')[1]
    b=(root/'ccraw'/name).read_bytes()
    assert hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==spec['sha'] and len(b)==spec['size']
    assert len(b)%2880==0
    data,p=read_head(b,0)
    assert p['SIMPLE']=='T' and p['NAXIS']=='0' and p['BITPIX']=='8'
    obs={}
    while data<len(b):
        start,t=read_head(b,data)
        assert t['XTENSION']=='BINTABLE' and t['NAXIS']=='2' and t['BITPIX']=='8'
        assert t['PCOUNT']=='0' and t['GCOUNT']=='1'
        r,N=int(t['NAXIS1']),int(t['NAXIS2']);k=t['EXTNAME']
        data=start+((r*N+2879)//2880)*2880
        if k not in ['METADATA','TMJ']:continue
        assert k not in obs and not any(l.startswith(('TSCAL','TZERO','TNULL','TDIM')) for l in t)
        names=[];mask='>'
        for i in range(1,int(t['TFIELDS'])+1):
            names.append(t['TTYPE%d'%i]);kind=t['TFORM%d'%i]
            if re.fullmatch('[0-9]+A',kind):mask+=kind[:-1]+'s'
            else:mask+={'D':'d','K':'q'}[kind]
        assert struct.calcsize(mask)==r and len(names)==len(set(names))
        obs[k]=[dict(zip(names,struct.unpack_from(mask,b,start+r*j))) for j in range(N)]
    assert data==len(b)
    out=[]
    for meta,tmj in zip(obs['METADATA'],obs['TMJ'],strict=True):
        key=meta['stack'].rstrip(b' \0').decode()
        assert key==tmj['stack'].rstrip(b' \0').decode()
        group=name.split('_')[0][2:]
        assert ('vd'+group) in key
        row={**meta,**tmj,'group':group,'stack':key}
        out.append(row)
    assert len(set(v['stack'] for v in out))==len(out)==N
    return name[9:-5],out
def files():
    d={}
    for f in db['files']:
        name,z=source(f)
        d.setdefault(name,[]).extend(z)
    return d
def basic(r):
    return r['valid']>0 and r['dt']>0 and r['z1']>0 and r['dz1']>0 and r['t']>0
def flag(r):
    return basic(r) and r['z1']/r['dz1']>50 and r['dz1']<.01 and r['t']/r['dt']>5 and r['dt']<1.
def summary(d):
    out={}
    for k,w in d.items():
        valid=[r for r in w if basic(r)];observed=[r for r in w if flag(r)]
        out[k]=dict(rows=len(w),valid=sum(r['valid']>0 for r in w),basic=len(valid),selected=len(observed),
            galaxies=sum(r['ngals'] for r in observed),
            zrange=[f(r['z1'] for r in observed) for f in (min,max)],
            npeaks_ge_2=sum(r['t_npeaks']>=2 for r in observed),
            bygroup=[sum(r['group']==g for r in observed) for g in sorted(set(t['group'] for t in w))],
            zero_dz=sum(r['dz1']==0 and r['valid']>0 for r in w),
            dt_ratio=[f((v['dt_low']+v['dt_up'])/v['dt'] for v in valid) for f in (min,max)])
    return out
if __name__=='__main__':print(json.dumps(summary(files()),indent=2))
