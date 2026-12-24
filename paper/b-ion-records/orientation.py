"""Ordered Hamiltonian-versus-conjugate predictions, not a measurement
of fundamental time reversal violation. All signs rely on the supplied calibration.
"""
from forecast import *
from collections import Counter
from scipy.stats import binom


def test(data,out):
    path=Path(out);path.mkdir(exist_ok=True,parents=True)
    states=np.load(Path(data)/'ideal_marginals.npy',allow_pickle=False)
    sets,labels=load(data)
    complete=[];chosen=[]
    for t,raw in enumerate(sets):
        n=raw.shape[1]
        # ±1 variable, two tails, all windows at once (no independence across windows).
        rad=np.sqrt(2*np.log(2*M/level)/n)
        for row,words in enumerate(raw):
            items=[]
            for j in range(18):
                axes=labels[row][j:j+3]
                ymask=int(''.join('1'if c in 'yY'else'0'for c in axes),2)
                plus=prediction(states[t,j],axes)
                minus=prediction(states[t,j].conj(),axes)
                involution=np.arange(8)^ymask
                verify(np.max(abs(minus-plus[involution]))<1e-12,'conjugate')
                d=plus-minus
                g=np.where(abs(d)<1.e-12,0,np.sign(d)).astype(np.int8)
                verify(np.all(g[involution]==-g),'antisymmetry')
                ideal=float(np.dot(g,plus))
                verify(abs(ideal-.5*abs(d).sum())<1.e-11,'total variation')
                if t==0 or 'Y'not in axes.upper() or 'X'not in axes:
                    verify(not np.any(g),'negative control')
                x=g[(words>>(17-j))&7]
                result=float(x.mean());lo=result-rad;hi=result+rad
                # A degenerate g is identically zero regardless of the data.
                if not np.any(g):lo=hi=0.
                pos=int((x==1).sum());neg=int((x==-1).sum())
                val=min(1.,2*binom.cdf(min(pos,neg),pos+neg,.5))
                item=dict(time=t,setting=row,start=j,axes=axes,shots=n,
                          rule=''.join('+-0'[{1:0,-1:1,0:2}[int(i)]]for i in g),
                          ideal=ideal,positive=pos,negative=neg,ties=n-pos-neg,mean=result,
                          lo=max(-1.,lo),hi=min(1.,hi),direction=int(lo>0)-int(hi<0),
                          forward_rejected=int(lo>ideal+1e-12 or hi<ideal-1e-12),
                          reverse_rejected=int(lo>-ideal+1e-12 or hi<-ideal-1e-12),
                          min_tv_to_symmetric=max(0.,lo,-hi)/2,
                          min_tv_to_reverse=max(0.,lo+ideal,-ideal-hi)/2,
                          p_flip_bonf=min(1.,M*val),first=x[:n//2].mean(),second=x[n//2:].mean())
                items.append(item)
            best=max(o['ideal']for o in items)
            first=next(o for o in items if o['ideal']>=best-1e-12)
            chosen.append(first)
            complete.extend(items)
    verify(len(chosen)==216 and len(complete)==M,'test counts')
    write(path/'orientation.csv',chosen)
    write(path/'orientation_all.csv',complete)
    for t in range(8):
        a=[r for r in chosen if r['time']==t and r['ideal']>1e-12]
        print(t,len(a),'forward/reverse',sum(r['direction']==1 for r in a),
              sum(r['direction']==-1 for r in a),
              'incompatible predictions +/-',sum(r['forward_rejected']for r in a),
              sum(r['reverse_rejected']for r in a),
              'sign flips',sum(r['p_flip_bonf']<=level for r in a))
    print('selected',Counter(r['direction']for r in chosen))
    b=[r for r in chosen if r['direction']==1]
    print('those positive in halves',sum(min(r['first'],r['second'])>0 for r in b))
    print('max lower bound',max(chosen,key=lambda r:r['min_tv_to_symmetric']))
    print('opposite rows',[(r['time'],r['setting'])for r in chosen if r['direction']==-1])
    return chosen


if __name__=='__main__':test(*(sys.argv[1:]or ('data','reproduction')))
