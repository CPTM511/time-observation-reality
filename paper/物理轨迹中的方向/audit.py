"""Descriptive summaries, including a post-hoc cross-check of the plateau endpoints."""
from protocol import *
from raw import bands
def main():
    stats=list(csv.DictReader((out/'raw_plateau.csv').open()))
    records=[];compare=[]
    for f in ['indep','sym3']:
        for a in ['x','y']:
            for m in dict.fromkeys(r['method'] for r in stats):
                z=np.array([[float(r[k]) for k in ['pre','post','ratio','demo_over_post']] for r in stats if (r['family'],r['axis'],r['method'])==(f,a,m)])
                assert len(z)==5
                records.append([f,a,m,z[:,2].min(),np.median(z[:,2]),z[:,2].max(),np.sum(z[:,0])/np.sum(z[:,1]),np.median(z[:,3]),np.sum(z[:,2]>1)])
        name=next(k for k in files if k.startswith(f)and k.endswith('_result.mat'))
        d=loadmat(file(name),squeeze_me=True)
        t=next(np.asarray(d[k]) for k in d if k in ('t','DT','time','T') and np.size(d[k])==10001)
        if np.ptp(t)<1:t*=1000
        assert abs(np.ptp(t)-200)<.01
        t=np.round(t,6)
        for key in ('sig2','sig2_drift'):
            for inc in (0,1):
                x,y=[d[key][(t>=l)&((t<=h)if inc else(t<h))].mean()for l,h in bands]
                compare.append([f,key,inc,x,y,x/y])
    save('raw_check','source axis mode minimum median maximum pooled demo_median above_one',records)
    save('plateau_check','source field inclusive before after ratio',compare)
if __name__=='__main__':main()
