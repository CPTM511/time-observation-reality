"""All checks use rational arithmetic in the four-dimensional Rosen metric.
Inputs are synthetic coordinates. Tables represent chosen geometric experiments, not detections.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from math import prod
def test(f):
    D=f['units'];cells=f['anchors']+[v for k,v in sorted(f['witnesses'].items(),key=lambda kv:int(kv[0]))]
    assert len(f['anchors'])==6
    masks=sorted(map(int,f['witnesses']))
    assert masks==[i for i in range(64) if i.bit_count()!=1]
    assert len(cells)==len(set(map(tuple,cells)))==64
    assert all(len(z)==5 and all(type(t)==int for t in z) for z in cells)
    mats=[tuple(F(t,D) for t in z) for z in cells]
    chk=0;ties=0;hit=0;minm=None;minsep=None;slope=[]
    for i,j in combinations(range(64),2):
        a,b,v,x,y=[q-p for p,q in zip(mats[i],mats[j],strict=True)]
        target=(i<6<=j and bool((1<<i)&masks[j-6]))
        chk+=1
        if not a:
            assert not b and not target and (x or y)
            ties+=1
            continue
        a2,b2,v2=(a,b,v) if a>0 else (-a,-b,-v)
        assert b2>0
        z=v2-x*x/a2-y*y/b2
        assert (z>0 and a>0) if target else z<0,(i,j,target,float(z))
        slope.append(b2/a2)
        if minm is None or abs(z)<minm:
            minm=abs(z);near=[i,j]
        if minsep is None or min(a2,b2)<minsep:minsep=min(a2,b2)
        hit+=int(target)
    assert (chk,hit)==(2016,186)
    return dict(type='rational inclusion and non-inclusion checks',strictly_timed=hit,pairs=chk,equal_u=ties,
        comparable_pairs_tested=chk-ties,min_absolute_slack=str(minm),near=near,min_slack_approx=float(minm),
        min_coordinate_gap=str(minsep),min_secant=str(min(slope)),max_secant=str(max(slope)))
if __name__=='__main__':
    root=Path(__file__).resolve().parent
    output=test(json.loads((root/'wave_points.json').read_text()))
    print(json.dumps(output,indent=2))
