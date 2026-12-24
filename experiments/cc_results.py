"""Post hoc joint sensitivity cases, no claims of actual coverage for age-derived data."""
from cc_joint import Joint
from cc_shapes import year_conversion,sky_clock
import json,sys
cases={
 'two':{},'one':{'name':'one'},'five':{'name':'five'},
 'half':{'factor':.5},'half5':{'name':'five','factor':.5},'drift1':{'bias':1.},
 'drift2':{'bias':2.},'half_drift':{'bias':1.,'factor':.5},
 'slow':{'ab':(-.5,1)},'sn100':{'name':'sn100'},'riess':{'name':'riess'},
 'johansson':{'name':'johansson'},'thomas':{'name':'thomas'},'uncut':{'name':'uncut'}}
def run(k,options):
    s=Joint(**options)
    coeff=[s.compute(tol=2.e-6)]
    q=coeff[0]
    table=dict(rc=s.Rc,nearest=q['inside'],distance_away=q['inside']-s.Rc)
    if q['inside']<s.Rc-1.e-5:
        for t in ['scale','time','F0']:
            g=[s.compute(t,sign,tol=2.e-6) for sign in [-1,1]]
            coeff.extend(g)
            x,y=-g[0]['inside'],g[1]['inside']
            table[t]=[x,y]
            if t=='scale':table['rd']=[x*sky_clock,y*sky_clock]
            if t=='F0':table['H0']=[year_conversion/y,year_conversion/x]
    else:
        assert q['outer']>s.Rc
    table.update(gap=max(x['gap'] for x in coeff))
    print(k,*[table.get(a) for a in ['distance_away','time','rd','gap']],file=sys.stderr,flush=True)
    return coeff,table
def main():
    big={};summary={}
    for k,v in cases.items():
        big[k],summary[k]=run(k,v)
    with open('cc_results_cert.json','w') as f:json.dump(big,f,separators=(',',':'))
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
