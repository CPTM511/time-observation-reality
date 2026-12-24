"""Prepare only plotted data, including raw-position extracts in 0.02 s steps, sections F.2, F.11, F.14 and F.17."""
from bath_data import *
from bath_rotor import model,metrics
def charts():
    a=center(data()[0])
    x=a[:,np.arange(12)[:,None]*30000+np.arange(0,1201,2)]
    y=json.load(open('bath_analysis.json'))['primary'][0]
    records=[dict(delta=d,s=q['success'])for d,q in zip(np.array(y['each']['percent'])[:,0],y['directions']['quartiles']['each'])]
    tr=json.load(open('bath_trial.json'))
    q,e=model()
    sim=[dict(name='F.18 Synthetic ring',v=metrics(q)['mom'])]
    for p in tr['probe']:
        if p['params'][0]==24 and p['params'][1]in [.1,.2,.5]:
            sim.append(dict(name='Synthetic ring, rate ratio '+str(p['params'][1]),v=p['mom']))
    for r in tr['hold']:
        sim.append(dict(name='Optical tweezers, lag '+str(r['lag']/100)+' s',v=r['test']['mom']))
    return dict(series=x.round(3),records=records,sim=sim)
if __name__=='__main__':put(charts())
