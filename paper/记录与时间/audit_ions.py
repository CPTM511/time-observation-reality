"""Cross checks with independent projector, norm and shot-score implementations.
Also constructs exact lower-order latent explanations of positive triplet tables.
"""
from pathlib import Path
import json,csv,math,itertools,sys
import numpy as np
from scipy.io import loadmat
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.linalg import expm
from functools import lru_cache

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
dirs={'X':X,'Y':Y,'y':-Y,'Z':Z}
signs=np.array(list(itertools.product([1.,-1.],repeat=3)))
char=np.prod(signs,axis=1)


def check(test,reason):
    if not test:raise ArithmeticError(reason)


def kron(operators):
    r=np.ones((1,1))
    for v in operators:r=np.kron(r,v)
    return r


@lru_cache(None)
def effects(axes):
    return np.array([kron((I+sign*dirs[axis])/2 for sign,axis in zip(s,axes))for s in signs])


def coshlog(x):return np.logaddexp(x,-x)-np.log(2)


def reconstruct_classical(p):
    goal=np.dot(char,np.log(p))
    if abs(goal)<1.e-13:a=0.
    else:a=brentq(lambda t:coshlog(4*t)-4*coshlog(2*t)+abs(goal),0.,100.,xtol=1.e-14)
    h1=-1 if goal>0 else 1
    field=a*(1+h1*signs[:,0]+signs[:,1]+signs[:,2])
    low=np.stack([np.ones(8),*signs.T,signs[:,0]*signs[:,1],signs[:,0]*signs[:,2],
                  signs[:,1]*signs[:,2]])
    c=(low@(np.log(p)-coshlog(field)))/8
    full=np.stack([np.exp(c@low+field),np.exp(c@low-field)])
    rec=full.sum(axis=0)/full.sum()
    return np.max(abs(p-rec))


def hidden_direct(j):
    # No basis change. Build the original YX matrices with their staggered signs.
    blocks=[]
    for r in range(3):
        g=range(r,20,3)
        op=sum(((-1)**a*j[a,b]/5)*kron(Y if k==a else X if k==b else I for k in g)
               for a in g for b in g if a!=b)
        ev=np.linalg.eigvalsh(op)
        check(abs(ev[0]+ev[-1])<1.e-11,'hidden norm')
        blocks.append(max(abs(ev)))
    return sum(blocks)


def score_check(data,path,J,labels,H):
    rows=list(csv.DictReader((path/'scores.csv').open()))
    worst=0.;emax=0.
    rates=list(csv.DictReader((path/'rates.csv').open()))
    block=hidden_direct(J)
    check(block<=float(rates[0]['worst_missing'])<block+.0001,'hidden certificate')
    print('direct hidden spectral norm',block)
    for t,raw in enumerate(data):
        rate=0.;rad=0.;lo=0.;hi=0.
        for rec in rows:
            if int(rec['time'])!=t:continue
            b=int(rec['row']);basis=labels[b]
            words=raw[b,1:];amp=0.;v=np.zeros(len(words));ideal=0.
            for i,letter in enumerate(basis):
                if letter not in 'Yy':continue
                for j,x in enumerate(basis):
                    if x!='X':continue
                    q=J[i,j]*((-1)**i)/15
                    v+=q*(1-2*(((words>>(19-i))^(words>>(19-j)))&1))*(1 if letter=='Y'else-1)
                    amp+=abs(q)
                    ideal+=q*H[t,i,j]
            mu=v.mean();radius=np.sqrt(2*np.log(19200)/len(words))
            worst=max(worst,abs(amp-float(rec['scale'])),abs(mu-float(rec['mean'])),
                      abs(ideal-float(rec['simulated'])))
            # Verify both endpoints are conservative, by direct products in
            # extended precision at a point just outside the stored interval.
            for side,which in [(1,'bet_high'),(-1,'bet_low')]:
                m=side*float(rec[which])/amp
                prod=[]
                for s in range(1,20):
                    w=(1-s/20)+(s/20)*(1-side*v/amp)/(1-m)
                    prod.append(np.prod(w.astype(np.longdouble)))
                ratio=np.mean(prod)/19200.
                check(.999999<ratio<1.00001,'test inversion')
                emax=max(emax,abs(ratio-1))
            rate+=mu;rad+=radius*amp;lo+=float(rec['bet_low']);hi+=float(rec['bet_high'])
        miss=float(rates[t]['worst_missing'])
        for k,n in [('row_hoeffding_low',rate-rad-miss),('row_hoeffding_high',rate+rad+miss),
                    ('low',lo-miss),('high',hi+miss)]:
            check(abs(float(rates[t][k])-n)<1.e-8,'rate value')
        check(float(rates[t]['mixed_state_lower'])<=float(rates[t]['mixed_state_upper']),'emptiness')
    check(worst<1.e-8,'score calculation')
    print('96 row scores error',worst,'boundary excess',emax)


def three_spins():
    # Dynamics only on 010, 001, 100, but calculate it in all eight dimensions.
    A=(kron([X,X,I])+kron([Y,Y,I])+kron([I,X,X])+kron([I,Y,Y]))/2
    err=0
    for t in np.linspace(.01,3,23):
        psi=expm(-1j*t*A)[:,2]
        q=np.einsum('i,xij,j->x',psi.conj(),effects('XZX'),psi)
        r=math.sin(math.sqrt(2)*t)**2
        ans=np.where(signs[:,1]>0,(1+signs[:,0]*signs[:,2])*r/4,(1-r)/4)
        err=max(err,np.max(abs(q-ans)))
    check(err<1e-12,'minimal mechanism')
    return err


def run(folder,out):
    p=Path(folder);o=Path(out)
    data=loadmat(p/'data_20.mat')['data'][0]
    theory=np.load(p/'ideal_marginals.npy',allow_pickle=False)
    sets=(p/'settings.txt').read_text().splitlines()
    J=np.array(json.loads((p/'couplings.json').read_text())['J'])[::-1,::-1]
    H=np.load(o/'reference_yx.npy',allow_pickle=False)
    score_check(data,o,J,sets,H)
    mx=0.;n=0;npos=0
    for r in csv.DictReader((o/'triplets.csv').open()):
        counts=np.array([int(r[f'c{i:03b}'])for i in range(8)])
        if counts.min()>0:
            mx=max(mx,reconstruct_classical(counts/counts.sum()))
            n+=1;npos+=float(r['p_bonf'])<=.01
    check(mx<1.e-12 and int(npos)==325,'latent simulation')
    print('latent fits',n,'primary',npos,'max error',mx,'three spins',three_spins())
    allor=list(csv.DictReader((o/'orientation_all.csv').open()))
    dif=0.;ndir=0;index=0
    for r in csv.DictReader((o/'forecast.csv').open()):
        if float(r['error_rate'])!=0:continue
        t,b,j=[int(r[k])for k in ['time','row','start']]
        G=sets[b][j:j+3]
        q=np.einsum('xij,ji->x',effects(G),theory[t,j]).real
        rev=np.einsum('xij,ji->x',effects(G).conj(),theory[t,j]).real
        dif=max(dif,np.max(abs(q-[float(r[f'q{i:03b}'])for i in range(8)])))
        score=np.where(abs(q-rev)>1e-12,np.sign(q-rev),0)
        rule=''.join('+'if x>0 else '-'if x<0 else'0'for x in score)
        check(rule==allor[index]['rule'],'orientation rule')
        bits=[int(format(v,'020b')[j:j+3],2)for v in data[t][b,1:]]
        check(abs(score[bits].mean()-float(allor[index]['mean']))<1e-12,'orientation mean')
        if int(r['primary']):
            ndir+=np.dot(np.log(q),char)*float(r['null_shift'])>0
        index+=1
    check(index==3888 and ndir==321 and dif<1.e-9,'predictions')
    print('projector check',index,'probability discrepancies',dif,'signs',ndir)


if __name__=='__main__':run(*sys.argv[1:])
