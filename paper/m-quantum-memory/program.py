"""Published, outcome-regrouped counts and inversion of the relabeling convention.
Source data by Giarmatzi et al., 2025; see original directory, MIT license."""
from pathlib import Path
from itertools import product,combinations
import csv,hashlib,json
import numpy as np
from scipy.stats import fisher_exact
from math import sqrt,log
base=Path(__file__).resolve().parent
out=base/'results';out.mkdir(exist_ok=True)
def write(name,cols,rows):
    cols=cols.split()
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(cols)
        for r in rows:
            assert len(r)==len(cols),(cols,r)
            w.writerow([format(x,'.12g')if isinstance(x,(float,np.floating)) else x for x in r])
    print(name,len(rows),flush=True)
files=[('NMN_lab_rslts.json','b52afa57cced174839059e6438e17dc49ead33ae6687c44f58f6f2c664dcdc43'),
       ('NMN_tomog_rerun.json','450db9360fbd162fd12e5be13655e45e1d19f29049f96c9fdb2ab6616b00c657')]
states=[x+y for x in 'xyz'for y in 'pm']
axes=list('xyz')
def load():
    names=[];data=[]
    for name,h in files:
        raw=(base/'raw'/name).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==h
        for tag,t in json.loads(raw).items():
            assert len(t)==324
            result=np.zeros((6,3,6,3,2,2),np.int64)
            for p,x,q,y in np.ndindex(6,3,6,3):
                row=t[','.join((states[p],axes[x],states[q],axes[y]))]
                assert len(row)==4
                for b,c in np.ndindex(2,2):
                    m=row[str(b)+str(c)]
                    assert isinstance(m,int) and m>=0
                    result[p,x,q,y,b,c]=m
            data.append(result)
            names.append(tag.replace(',','_'))
    return names,np.array(data)
names,archive=load()
def regroup(t):
    u=t.copy()
    idx=np.arange(6)^1
    # If B has outcome 1, the state prepared by the same pulse has the opposite sign.
    u[...,1,:]=np.take(t[...,1,:],idx,axis=-3)
    return u
raw=regroup(archive)
assert np.array_equal(regroup(raw),archive)
totals=raw.sum(axis=(-1,-2))
N=totals[:,0,0,0,0]
def key(p,x,q,y):return ' '.join((states[p],axes[x],states[q],axes[y]))
def context():
    mask=archive.sum(axis=(-1,-2))
    rows=[];pairs=[];axis=[]
    a=raw[...,0,:].sum(axis=-1)
    assert np.all(totals==N[:,None,None,None,None])
    alltests=len(names)*6*3*153
    for k,tag in enumerate(names):
        M=int(N[k]);r=sqrt(log(2*alltests/.05)/M)
        line=[tag,M,mask[k].min(),mask[k].max(),totals[k].sum(),
              np.sum(totals[k]==M),np.sum(mask[k]==M)]
        cand=[];nrej=0
        for p,x in np.ndindex(6,3):
            hit=a[k,p,x]
            i,j=np.unravel_index(hit.argmax(),hit.shape)
            l,h=np.unravel_index(hit.argmin(),hit.shape)
            A,B=int(hit[i,j]),int(hit[l,h])
            gap=(A-B)/M
            pv=fisher_exact([[A,M-A],[B,M-B]]).pvalue
            nrej+=(gap>r)
            # Only the largest ABSOLUTE contrast is tested in each panel here.
            # Adjustment uses all possible pairs, including those not displayed.
            cand.append([tag,states[p],axes[x],states[i],axes[j],states[l],axes[h],
                         A,B,M,gap,r,pv,min(1,alltests*pv),max(0,gap-r)/2])
            # Axis label changes versus sign and readout choices
            for label,arr in zip(['operation_axis','operation_sign','last_measurement'],
                                  [hit.reshape(3,2,3).sum(axis=(1,2)),hit[::2].sum(axis=1)-hit[1::2].sum(axis=1),hit.sum(axis=0)]):
                axis.append([tag,states[p],axes[x],label,*arr,M])
        cand.sort(key=lambda x:-x[10])
        rows.append([*line,cand[0][10],r,nrej,sum(z[13]<.05 for z in cand)])
        pairs+=cand
        print(tag,*line[1:5],line[-1],round(cand[0][10],5),round(r,5),nrej,rows[-1][-1])
    write('program','time n raw_group_min raw_group_max sum constant grouped_equal gap max_Hoeffding count_H count_Fisher',rows)
    write('early','time first B rot_hi C_hi rot_lo C_lo m0_hi m0_lo n gap bound fisher adjusted min_bias',pairs)
    write('axes','time first B test x y z n',axis)
if __name__=='__main__':context()
