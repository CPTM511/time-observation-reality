"""Read all archived comparator outputs with filters and no missing-value imputation.
Work in 1e-18 per unit. No application of an additional gravity model here.
"""
from dataclasses import dataclass
from decimal import Decimal as D,getcontext
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import io,csv,itertools,os,sys
import numpy as np
getcontext().prec=54
HERE=Path(__file__).parent
OUT=HERE/'results'
FILES={
 2022:('17107693','6168e24a0c29ce0929e9651460f11ea77f151176e1ba3d0fe3428e1e08bd56bd'),
 2023:('16539534','1da17551f7a4920d5c1cd3df82d19ff28fc5afbadbd8390810af77393aed4989')}
NAMES={'INRIM_ITYb1':'IT','SYRTE_Sr2':'FS','PTB_Sr3_CombKnoten':'DS','PTB_Yb_CombKnoten':'DY',
       'PTB_In_CombKnoten':'DI','PTB_Yb1E2_CombYb':'DE','NPL_YbE3':'UY','NPL_Sr1':'US','SYRTE_Hg':'FH'}
def check(b,tag):
    if not b:raise ValueError(tag)

def store(name,data):
    data=list(data)
    keys=list(dict.fromkeys(k for row in data for k in row))
    with (OUT/(name+'.tsv')).open('w',encoding='utf-8',newline='')as fp:
        w=csv.DictWriter(fp,fieldnames=keys,lineterminator='\n',delimiter='\t')
        w.writeheader()
        for r in data:w.writerow({k:(f'{v:.12g}'if isinstance(v,(float,np.floating))else v)for k,v in r.items()})

def archive(year):
    name,checksum=FILES[year]
    path=Path(os.getenv('OPEN_CLOCK_DATA',HERE/'inputs'))/(name+'.zip')
    check(sha256(path.read_bytes()).hexdigest()==checksum,'SHA256'+name)
    return ZipFile(path)
def split(name):
    # Deposited directory lists oscillator B followed by A; check against metadata.
    if name=='NPL-Yb+(E3)-NPL-Sr1':return 'UY','US'
    b,a=name.split('-')
    return NAMES[b],NAMES[a]
def metadata(z):
    folders=sorted(f[:-1]for f in z.namelist()if f.endswith('/'))
    meta={};ref={}
    for name in folders:
        B,A=split(name)
        yaml,=[f for f in z.namelist() if f.startswith(name+'/') and f.endswith('.yml')]
        d={s.split(': ')[0].strip('- '):s.split(': ')[1].strip().strip("'")for s in z.read(yaml).decode().splitlines()if ': 'in s}
        check(d['name']==name,name)
        for k,n in [('nu0B',B),('nu0A',A)]:
            val=D(d[k])
            check(val==ref.setdefault(n,val),(name,'mismatch',n,val,ref[n]))
        rho=D(d['numrhoBA'])/D(d['denrhoBA'])
        s=D(d['sB'])/ref[B]
        c=(rho*ref[A]/ref[B]-1)*10**18
        meta[name]=(B,A,s,c,d)
    return meta,ref
@dataclass
class Link:
    b: str
    a: str
    t: np.ndarray
    y: np.ndarray
    c: D
    source: str
    meta: dict
    @property
    def key(self):return self.b+'-'+self.a

def getnet(year,report=None,files=None):
    graph={}
    with archive(year) as z:
        meta,ref=metadata(z)
        for folder,(B,A,s,c,d)in meta.items():
            dat=sorted(f for f in z.namelist()if f.startswith(folder+'/')and f.endswith('.dat'))
            grid=[];raw=[];flags=[];fracs=[]
            for f in dat:
                content=z.read(f)
                x=np.loadtxt(io.BytesIO(content),comments='#',usecols=(0,1,2),ndmin=2)
                check(x.shape[1]==3 and len(x)>0 and np.all(np.isfinite(x[:,[0,2]])),f)
                tau=x[:,0]*86400.
                j=np.rint(tau).astype(np.int64)
                a=max(abs(tau-j))
                ok=(x[:,2]!=0)
                check(np.all(np.isfinite(x[ok,1])),(f,'nonfinite valid'))
                if files is not None:files.append(dict(year=year,name=f,n=len(x),nvalid=ok.sum(),
                    max_jitter_in_s=a,first=j.min(),last=j.max(),max_flag=x[:,2].max(),min_flag=x[:,2].min()))
                fracs.append(a)
                grid.append(j);raw.append(x[:,1]);flags.append(x[:,2])
            t=np.concatenate(grid);y=np.concatenate(raw);flag=np.concatenate(flags)
            keep=flag!=0
            # MJD columns printed to 6 decimals = <=0.0432 s nearest-grid rounding.
            check(max(fracs)<=.043206 and np.all(np.isfinite(y[keep])),(folder,max(fracs)))
            trial=t[keep]
            ix=np.argsort(trial)
            tv=trial[ix]
            check(np.all(np.diff(tv)>0),(folder,'valid duplicates',sum(np.diff(tv)==0)))
            val=y[keep][ix]*1e18*float(s)+float(c)
            e=Link(B,A,tv,val,c,folder,d)
            check((B,A)not in graph and (A,B)not in graph,'duplicate pair')
            graph[B,A]=e
            if report is not None:
                report.append(dict(year=year,name=folder,edge=e.key,n_files=len(dat),n=len(t),valid=len(tv),
                   flags=','.join('%g'%v for v in np.unique(flag)),days=len(np.unique(tv//86400)),
                   min_mjd=tv.min()/86400,max_mjd=tv.max()/86400,max_jitter=max(fracs),n_duplicate_raw=sum(np.diff(np.sort(t))==0),
                   sign_B=B,sign_A=A,nuB=ref[B],nuA=ref[A],scale_minus1=s-1,add_offset=c,
                   grsB=d.get('grsB',''),grsA=d.get('grsA',''),mean=val.mean(),sd=val.std(ddof=1),
                   min=val.min(),max=val.max()))
    return graph

def directed(g,i,j):
    if (i,j)in g:return 1,g[i,j]
    return -1,g[j,i]
def triangles(g):
    for tri in itertools.combinations(sorted({i for key in g for i in key}),3):
        ring=list(zip(tri,tri[1:]+tri[:1]))
        if all((i,j)in g or (j,i)in g for i,j in ring):
            yield tri,[directed(g,i,j)for i,j in ring]
def main():
    reports=[];files=[]
    for year in FILES:
        g=getnet(year,reports,files)
        print(year,len(g),len(list(triangles(g))),sum(len(e.t)for e in g.values()))
    print('all rows',sum(a['n']for a in reports))
    store('edges',reports);store('files',files)
if __name__=='__main__':main()
