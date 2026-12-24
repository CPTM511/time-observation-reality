"""Independent raw-word decoding and interval arithmetic for retained cases.
Also check drift with individual third-axis backgrounds and both half-files."""
import numpy as np
import csv,json,hashlib
from math import sqrt,comb,log,exp
from flint import arb as F,ctx
from scipy.io import loadmat
from scipy.stats import fisher_exact,chi2_contingency
from pair_screen import data,out,save
ctx.prec=180
def val(x):return float(x.mid())
def read():
    labels=(data/'settings.txt').read_text().splitlines()
    blob=data/'data_20.mat'
    assert hashlib.sha256(blob.read_bytes()).hexdigest()=='59d9785422fdb383dc18c62884e9fc28b656f2c22d6692357a18465fc4b98aee'
    A=loadmat(blob,squeeze_me=True)['data']
    return labels,A
def forrow(target,settings,m):
    t,i,j,n,s1,s2=[int(target[z])for z in 't i j n sign1 sign2'.split()]
    assert s1==-s2 and target['crossed']=='1'
    spare=next(w for w in range(3)if w not in [i%3,j%3])
    counts=np.zeros((3,2,3,4),int)
    keys=['XY','YX','ZZ']
    raws=[]
    for row in m[t]:
        ind=int(row[0]);lab=settings[ind]
        key=lab[i].upper()+lab[j].upper()
        if key not in keys:continue
        h=keys.index(key);b='XYZ'.index(lab[spare].upper())
        for num,w in enumerate(row[1:]):
            ss=format(int(w),'020b')
            x=-1 if (ss[i]=='1')^(lab[i]=='y') else 1
            y=-1 if (ss[j]=='1')^(lab[j]=='y') else 1
            idx=(2*int(x<0)+int(y<0)) if h==2 else int((s1 if h==0 else s2)*x*y<0)
            counts[b,int(num>=len(row)//2),h,idx]+=1
        raws.append([t,i,j,key,ind,lab[spare].upper(),*counts[b,:,h,:].sum(0)])
    def test(z):
        totals=z.sum(1)
        assert len(set(totals))==1
        N=F(int(totals[0]))
        uu=F(1)-2*F(int(z[0,1]))/N
        vv=F(1)-2*F(int(z[1,1]))/N
        a,b,c,d=[(F(int(q))/N).sqrt()for q in z[2]]
        demand=(uu+vv)/F(2).sqrt()
        capacity=2*(a*c+b*d)
        return demand,capacity,demand-capacity,4*b*c,4*min(b*c,a*d),2*(a*b+c*d)
    full=counts.sum((0,1))
    assert full[2].tolist()==[int(target[k])for k in ('pp','pm','mp','mm')]
    assert full[:2,0].sum()==int(target['hits'])
    demand,cs,gap,UQ,sep,rev=test(full)
    assert F('.000000000001')>abs(gap-F(target['s_gap']))
    assert demand*F(2).sqrt()<UQ
    stab=[];groups=counts.sum(1)
    def chk(k,g):
        a,b,c,_,_,_=test(g)
        stab.append([t,i,j,k,int(g[2].sum()),val(a),val(b),val(c)])
    for k,x in enumerate(groups):
        chk('XYZ'[k],x);chk('drop'+'XYZ'[k],full-x)
    for k,x in enumerate(counts.sum(0)):chk('half'+str(k),x)
    import itertools
    vals=[val(test(np.stack([groups[k,u]for u,k in enumerate(v)]))[2])
          for v in itertools.product(range(3),repeat=3)]
    tests=[]
    for h in range(3):
        q=groups[:,h,:(4 if h==2 else 2)]
        het=chi2_contingency(q,correction=False)[1]
        tests.append([t,i,j,keys[h],het,
                      min(fisher_exact([[q[k,s],q[k].sum()-q[k,s]],
                      [q[:,s].sum()-q[k,s],q.sum()-q[k].sum()-q[:,s].sum()+q[k,s]]]).pvalue
                      for k in range(3)for s in range(1 if h<2 else 4))])
    def bound(prefix):
        a,b,c,w=[F(target[prefix+z])for z in ('theta1','theta2','center','bet')]
        fac=[1+w*(1/F(2).sqrt()-c),1+w*(-1/F(2).sqrt()-c),
             *[1+w*(2*c-v) for v in [a,b,1/a,1/b]]]
        assert all(v>0 for v in fac)
        counts1=[*full[:2,:2].sum(0),*full[2]]
        loge=sum(int(o)*v.log()for o,v in zip(counts1,fac))
        mc=F((2*n+1)*comb(n+3,3)*153216).log()
        prob=(mc-loge).exp()
        delta=(loge-mc-F(100).log())/(n*w)
        return loge,prob,delta
    L,P,D=bound('');L2,P2,D2=bound('r')
    assert P<F('.01')and D2>0
    assert abs(L-F(target['log_e']))<F('1e-8') and abs(D2-F(target['allowance']))<F('1e-8')
    J=json.loads((data/'couplings.json').read_text(),parse_float=str)['J']
    g=2*max(F(J[19-i][19-j]),F(J[19-j][19-i]))
    rates=[s2*g*F(2).sqrt()*demand,g*sep,g*F(2).sqrt()*cs,g*F(2).sqrt()*rev,g*UQ,g*F(2).sqrt()*D2]
    rst=[t,i,j,*[val(x)for x in rates],min(vals),max(vals),min(z[-1]for z in stab),min(z[-1]for z in tests)]
    cert=[t,i,j,*[z.str(20)for z in (g,demand,cs,gap,L,P,D2,*rates)]]
    return rst,cert,stab,tests,raws
def run():
    labs,m=read();sets=[[]for _ in range(5)]
    with (out/'retained.csv').open() as f:
        rows=list(csv.DictReader(f))
    for row in rows:
        r=forrow(row,labs,m)
        sets[0].append(r[0]);sets[1].append(r[1])
        for j in (2,3,4):sets[j].extend(r[j])
        print(r[0][:3],*[round(x,5)for x in r[0][3:]])
    heads='t i j ';rates='signed sep trusted reverse quantum margin'
    for nm,head,rr in zip(['rates','certificates','split_cells','background','retained_counts'],
      [rates+' min27 max27 min_split min_p','twoJ demand capacity gap log_e p_bound allowance '+rates,
       'sample n demand capacity gap','axes chi2_p min_fisher','axes setting spare c0 c1 c2 c3'],sets):
        save('j_'+nm,heads+head,rr)
if __name__=='__main__':run()
