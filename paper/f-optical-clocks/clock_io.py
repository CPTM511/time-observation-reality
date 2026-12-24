"""Check published bytes and expose numerical columns without changing originals."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import csv,io
import numpy as np
BASE=Path(__file__).parent
OUT=BASE/'results'
RAW=BASE/'inputs'
C=299792458
SCALE=C*C*1e-17  # m^2 s^-2 per 10^-17
G_W=9.803*.01*1e19/(C*C)
CHECK={
    'ptb-clock.zip':'c8c0a5baac3dbe04755b320a84efe4de040ba036a23256308e3daabf54c184cf',
    '8184043-Fig1.csv':'5ff66b2229f9c3b57d0fd2fa27e38aa773e9bfb597441c22393f9a65a36fed61',
    '8184043-Fig2.csv':'2df463bc8840f1b366d6acd9e361bf58322b844b72f6309641fc66e60735bc30',
    '8184043-Fig3.csv':'a4384040d5678893b4df15ea0be2980661023305f5009de876179fab1dea632f',
    '8184043-Fig4.csv':'3c14df355b5cf1e6dcf138cf3b3de750f59ad270091e7874c70ad05204fa988d'}
def require(t,tag):
    if not t:raise ArithmeticError(tag)
def raw(name):
    s=(RAW/name).read_bytes()
    require(sha256(s).hexdigest()==CHECK[name],name)
    return s
def ptb():
    from datetime import datetime
    with ZipFile(io.BytesIO(raw('ptb-clock.zip')))as z:
        require(z.testzip()is None,'CRC')
        r=list(csv.DictReader(z.read('ratio_data.csv').decode().splitlines()[5:],delimiter=';'))
        for t in r:
            stamp=datetime.strptime(t['Date'],'%d.%m.%Y')
            filename=stamp.strftime('%Y%m%d')+'_'+t['Campaign'].lower().replace(' ','')+'.csv'
            t['stamp']=stamp
            t['samples']=z.read(filename).decode().splitlines()
        require(len(r)==15 and len(z.namelist())==17,'PTB scale')
        return r
def fig(n):
    rows=list(csv.reader(io.StringIO(raw('8184043-Fig%d.csv'%n).decode())))
    require(all(len(a)==len(rows[0])for a in rows),n)
    return rows[:2],np.array([[float(i)if i else np.nan for i in r]for r in rows[2:]])
def write(name,rows):
    rows=list(rows)
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with (OUT/(name+'.tsv')).open('w',encoding='utf-8',newline='')as fp:
        w=csv.DictWriter(fp,keys,delimiter='\t',lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:(f'{v:.13g}'if isinstance(v,(float,np.floating))else v)for k,v in r.items()})
