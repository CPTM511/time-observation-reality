"""Input manifest and provenance. Reading this module makes no network call.
Optional download runs only when explicitly invoked with --download."""
from pathlib import Path
import hashlib,numpy as np,sys,os,csv
base=Path(__file__).resolve().parent
source=Path(os.environ.get('GW_ORIGINAL',base/'input'))
out=base/'results';out.mkdir(exist_ok=True)
direct='https://dcc.ligo.org/public/0150/P1800061/011/'
zurl='https://zenodo.org/api/records/20378418/files/'
h={
'low':'c641b776bc4a65fc101d84989b8f12597d2936031219c65d69a5c824d69c464a',
'high':'619c3469e23a3fb324bc6f2cf12229c15cac907e424c2fc4f134294cdca4bb2c'}
hashes5={
'icarogw_fullpop_spectral_xi0_narrow.json':'ebbba2365a99e189989a25f1f1303606',
'icarogw_fullpop_spectral_xi0_wide.json':'38fa3f5544b6aae5ea9b94dfe21fe2c9',
'gwcosmo_fullpop_des_xi0_wide.json':'b54a09313934d3667a7f5c388cae2ef4',
'gwcosmo_fullpop_des_xi0_narrow.json':'36f9c44a3354671c5b2a335e84d597b2'}
def samples_17(spin):
    return spin+'_spin_PhenomPNRT_posterior_samples.dat.gz'
def meta():
    for spin,z in h.items():
        tag=samples_17(spin)
        yield 'siren','gw17_'+tag,direct+tag,'sha256',z
    for tag,z in hashes5.items():yield 'catalog','GW5-'+tag,zurl+tag+'/content','md5',z
def checksum(path,method):
    with path.open('rb')as f:return hashlib.file_digest(f,method).hexdigest()
def read17(spin):
    path=source/('gw17_'+samples_17(spin))
    assert checksum(path,'sha256')==h[spin]
    a=np.genfromtxt(path,names=True)
    assert len(a)=={'low':3952,'high':9117}[spin]
    x=a['luminosity_distance_Mpc']
    c=a['costheta_jn']
    assert np.all(np.isfinite(x)) and min(x)>0 and min(c)>-1 and max(c)<1
    return x,c
def save(name,fields,rows):
    cols=fields.split()
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='')as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(cols)
        for r in rows:
            assert len(cols)==len(r),(r,cols)
            w.writerow([format(v,'.12g')if isinstance(v,(float,np.floating))else v for v in r])
    print(name,len(rows),flush=True)
def download(kind):
    from urllib.request import urlopen
    import shutil
    source.mkdir(exist_ok=True)
    for group,name,url,method,tag in meta():
        if kind not in [group,'all']:continue
        path=source/name
        if path.exists() and checksum(path,method)==tag:continue
        tmp=path.with_suffix(path.suffix+'.part')
        with urlopen(url,timeout=180)as inp,tmp.open('wb')as outp:shutil.copyfileobj(inp,outp)
        if checksum(tmp,method)!=tag:raise ValueError('source changed: '+url)
        tmp.replace(path)
        print('verified',name)
if __name__=='__main__':
    save('files','group filename url digest value',list(meta()))
    if '--download'in sys.argv:download(sys.argv[sys.argv.index('--download')+1])
