"""Independent pass, using literal MJD text and exact integer additions.
No reference frequencies or orbital corrections applied in this file.
All raw delta columns multiplied by 10^50 exactly before summing.
1e-32 of the displayed unit 1e-18 is the integer quantum.
"""
from collections import defaultdict
from itertools import combinations
from decimal import Decimal as D,getcontext
from pathlib import Path
from math import sqrt
import csv
from zipfile import ZipFile
import os
getcontext().prec=56
HERE=Path(__file__).parent
DST=HERE/'results'
PREFIX=Path(os.getenv('OPEN_CLOCK_DATA',HERE/'inputs'))
FILES={2022:'17107693.zip',2023:'16539534.zip'}
NODES={'PTB_Sr3_CombKnoten':'DS','PTB_In_CombKnoten':'DI','SYRTE_Sr2':'FS',
  'PTB_Yb_CombKnoten':'DY','PTB_Yb1E2_CombYb':'DE','INRIM_ITYb1':'IT',
  'NPL_YbE3':'UY','SYRTE_Hg':'FH','NPL_Sr1':'US'}
O=10**32
def check(x,msg):
    if not x:raise ValueError(msg)
def rawkeys(p):
    name=p.split('/')[0]
    if name=='NPL-Yb+(E3)-NPL-Sr1':return 'UY','US'
    u,v=name.split('-')
    return NODES[u],NODES[v]
def readrows(label):
    return list(csv.DictReader((DST/(label+'.tsv')).read_text().splitlines(),delimiter='\t'))
def write(label,t):
    with (DST/(label+'.tsv')).open('w',newline='')as fp:
        wr=csv.DictWriter(fp,list(t[0]),delimiter='\t',lineterminator='\n')
        wr.writeheader();wr.writerows(t)
def decode(w):
    # Convert literal mantissa/exponent into value and last printed unit.
    v,k=w.lower().split(b'e')
    part=v.partition(b'.')
    n=int(part[0]+part[2]);p=50+int(k)-len(part[2])
    check(p>=0,'precision')
    u=10**p
    return n*u,u if n else 0  # Literal zero printed in scientific notation.
def audit(year):
    z=ZipFile(PREFIX/FILES[year])
    bydate=defaultdict(list)
    totals=defaultdict(lambda:[0,0,0])
    checks=defaultdict(lambda:[0,0,0,0,0,0,0,0,0])
    for n in z.namelist():
        if n.endswith('.dat'):bydate[n.split('/')[1][:10]].append(n)
    for date,fs in sorted(bydate.items()):
        cache={};mjd=set()
        for f in fs:
            sign=rawkeys(f);ordered=tuple(sorted(sign))
            check(ordered not in cache,(date,ordered))
            a=totals[sign];tmp={}
            for line in z.open(f):
                if line.startswith(b'#')or not line.strip():continue
                stamp,val,flag,*_=line.split()
                a[2]+=1
                if not int(flag):continue
                check(len(stamp)==12 and stamp[5:6]==b'.','time format')
                mjd.add(stamp[:5])
                k=stamp[6:]
                freq,u=decode(val)
                if k in tmp:raise ValueError('duplicated stamp')
                tmp[k]=(freq,u)
                a[0]+=1;a[1]+=freq
            cache[ordered]=(1 if ordered==sign else -1,tmp)
        check(len(mjd)<=1,('MJD spans a day',date,mjd))
        nodes=sorted({i for k in cache for i in k})
        for a,b,c in combinations(nodes,3):
            if any(k not in cache for k in ((a,b),(b,c),(a,c))):continue
            sa,A=cache[a,b];sb,B=cache[b,c];sc,C=cache[a,c]
            acc=checks['-'.join((a,b,c))]
            t=A.keys()&B.keys()&C.keys()
            for k in t:
                i,ui=A[k];j,uj=B[k];l,ul=C[k]
                x=sa*i+sb*j-sc*l
                # Control: same file signs, no corrections for edge directions.
                v=i+j+l
                acc[0]+=1;acc[1]+=x;acc[2]+=x*x;acc[3]=max(acc[3],abs(x))
                acc[4]+=v;acc[5]+=v*v
                acc[6]=max(acc[6],min(x%O,(-x)%O))
                acc[7]=max(acc[7],ui+uj+ul)
                if abs(2*x)>ui+uj+ul:acc[8]+=1
    z.close()
    edges={r['edge']:r for r in readrows('edges') if int(r['year'])==year}
    verify=[]
    for key,(n,v,count)in totals.items():
        e='-'.join(key);row=edges[e]
        check(n==int(row['valid'])and count==int(row['n']),(e,n,count))
        m=v/(n*O)
        check(abs(m-float(row['mean']))<max(2e-8,abs(m)*2e-11),e)
        verify.append(dict(year=year,edge=e,n=n,raw_mean=m,integer_sum_1e50=v))
    out=[]
    for r in readrows('triangles'):
        if int(r['year'])!=year:continue
        tag=r['cycle'];n,x,xx,z1,v,vv,d,w,q=checks[tag]
        check(n==int(r['n']),(tag,n))
        mean=x/(n*O);sd=sqrt(n*xx-x*x)/(n*O);unsigned=sqrt(n*vv-v*v)/(n*O)
        for y,j in [(mean,'sync_mean'),(sd,'sd_sync'),(z1/O,'peak_abs_sync')]:
            check(abs(y-float(r[j]))<5e-9,(tag,j,y,r[j]))
        out.append(dict(year=year,cycle=tag,n=n,mean=mean,std=sd,peak=z1/O,
                   std_file_signs=unsigned,integer_gap=d/O,print_bound=w/(2*O),
                   outside_print_only=q,integer_sum_1e50=x))
    return out,verify
if __name__=='__main__':
    out=[];edge=[]
    for yy in FILES:
        a,b=audit(yy)
        print(yy,len(a),len(b),sum(r['n']for r in a),sum(r['n']for r in b),flush=True)
        out+=a;edge+=b
    write('integer_check',out);write('edge_check',edge)
