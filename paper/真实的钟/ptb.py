"""Reanalysis of Grotti et al., DOI 10.7795/720.20250315. No timestamps inferred.
Means in units of 1e-17; U in m^2/s^2. Statistical and systematic terms separated.
"""
from clock_io import ptb,SCALE,write,require
import numpy as np
from itertools import combinations

U0,S0=3915.88,.30
def prepare():
    r=ptb()
    column=lambda t:np.array([float(e[t]) for e in r])
    samples=[np.array(e['samples'],float)*1e17 for e in r]
    t=np.array([(u['stamp']-r[0]['stamp']).days for u in r])
    group=np.array([['Local 1','Remote','Local 2'].index(v['Campaign'])for v in r])
    y=column('Sr2-Sr1')
    s=column('u_stat')
    u=column('u_tot')
    components={'stat_%02d'%i:np.eye(15)[i]*s[i]for i in range(15)}
    for k in ('u_Sr1_noL','u_Sr2_noL'):components[k]=column(k)
    for k in ('u_Sr1_L','u_Sr2_L','u_grav'):
        for i in (0,1,2):components[k+'_'+str(i)]=column(k)*(group==i)
    B=np.array(list(components.values())).T
    require(max(abs(np.linalg.norm(B,axis=1)-u))<.01,'budget')
    first=group==0
    z=y[first];w=u[first]**-2
    R=np.sqrt(w@((z-np.average(z,weights=w))**2)/(len(z)-1))
    return r,samples,t,group,y,s,u,B,list(components.keys()),R

def norm(v):
    return v/sum(v)
def estimates():
    r,samples,t,group,y,s,u,B,keys,R=prepare()
    b=np.where(group==0,R,1.)
    S=B*b[:,None];V=S@S.T
    d=u*b
    D=[v['Date']for v in r]
    means=np.array([a.mean()for a in samples])
    count=np.array([len(a)for a in samples])
    obs=[]
    for i,a in enumerate(samples):
        corr=np.corrcoef(a[:-1],a[1:])[0,1]
        obs.append(dict(date=D[i],n=count[i],mean_minus_table=means[i]-y[i],within_half_step=abs(means[i]-y[i])<=.005,
            hypothetic_iid_se=np.std(a,ddof=1)/np.sqrt(len(a)),ratio_to_u_stat=np.std(a,ddof=1)/np.sqrt(len(a))/s[i],
            adjacent_corr=corr,budget_diff=np.linalg.norm(B[i])-u[i]))
    write('day_audit',obs)
    print('n, mismatches, R',sum(count),sum(abs(means-y)>.005),R)
    warm=group==1
    def weights(base):
        return norm(base*warm),norm(base*~warm)
    def calc(tag,p,q,yy=y,SS=S):
        w=p-q;v=SS@SS.T
        gap=w@yy*SCALE;sg=np.linalg.norm(w@SS)*SCALE
        z=(gap-U0)/np.hypot(sg,S0)
        return dict(case=tag,remote=p@yy,local=q@yy,remote_u=np.linalg.norm(p@SS),local_u=np.linalg.norm(q@SS),
            rho=(p@v@q)/(np.linalg.norm(p@SS)*np.linalg.norm(q@SS))if sum(abs(q))>0 else None,
            U=gap,u=sg,minus_geo=gap-U0,z=z,rel=gap/U0-1,relative_u=np.hypot(sg/U0,gap*S0/U0**2))
    p,q=weights(d**-2)
    main=calc('published_method',p,q)
    print(main)
    out=[main,calc('row_means',p,q,means),calc('no_Birge',*weights(u**-2),SS=B),
        calc('Birge_rounded_1.7',*weights((u*np.where(group==0,1.7,1))**-2),SS=B*np.where(group==0,1.7,1)[:,None]),
        calc('identical_days',*weights(np.ones_like(d))),
        calc('pooled_seconds',*weights(count),means),
        calc('stat_only_weights_full_budget',*weights((s*b)**-2)),
        calc('no_local_reference',p,np.zeros_like(q)),calc('no_correlations',p,q,SS=np.diag(np.linalg.norm(S,axis=1)))]
    q0=norm((group==0)/d**2);q2=norm((group==2)/d**2)
    z=(p@t-q0@t)/(q2@t-q0@t)
    blend=(1-z)*q0+z*q2
    out.extend([calc('before',p,q0),calc('after',p,q2),calc('linear',p,blend)])
    print('drift blend',z,'pre-post', (q2-q0)@y, np.linalg.norm((q2-q0)@S))
    # No rounding of covariance is introduced when changing weights.
    for with_drift in (False,True):
        X=np.column_stack((np.ones(len(t)),warm,t/365)) if with_drift else np.column_stack((np.ones(len(t)),warm))
        H=np.linalg.solve(V,X);w=H@np.linalg.inv(X.T@H)[:,1]
        a=calc('GLS_linear'if with_drift else 'GLS_constant',w*warm,-w*~warm)
        a['sum_abs_weights']=sum(abs(w))
        out.append(a)
    write('ptb_models',out)
    write('components',[dict(component=k,weighted_sign=(p-q)@S[:,i],variance_m4_s4=(((p-q)@S[:,i])*SCALE)**2)for i,k in enumerate(keys)])
    loo=[]
    for i in range(15):
        J=(np.arange(15)!=i)
        rr=calc(D[i],*weights(J/d**2))
        rr['change_fixed_Birge']=rr['U']-main['U']
        f=(group==0)&J
        v=u[f]**-2
        Rnew=np.sqrt(v@((y[f]-np.average(y[f],weights=v))**2)/(sum(f)-1))
        bn=np.where(group==0,Rnew,1.)
        rn=calc('recalc',*weights(J/(u*bn)**2),SS=B*bn[:,None])
        rr.update(R_with_day_out=Rnew,U_refit=rn['U'],u_refit=rn['u'])
        loo.append(rr)
    write('omit_day',loo)
    print('loo',min(a['U']for a in loo),max(a['U']for a in loo),min(a['U_refit']for a in loo),max(a['U_refit']for a in loo))
    # Exact interval projection using pairwise conditions for bounded noise
    # and a Lipschitz unknown common clock offset as a function of date.
    def critical(q,theta=None):
        return max([0.]+[(abs((y[i]-y[j])-(theta or 0.)*(int(warm[i])-int(warm[j])))-q*(d[i]+d[j]))/abs(t[j]-t[i])
                   for i,j in combinations(range(len(t)),2)if theta is not None or warm[i]==warm[j]])
    drift=[]
    for qlevel in [0,1,1.5,2,3]:
        lmin=critical(qlevel)
        lgeo=critical(qlevel,U0/SCALE)
        lzero=critical(qlevel,0.)
        for L in [0,.001,.005,.01,.03,.1,.3,1,10,50,lmin,lgeo,lzero]:
            lo=-np.inf;hi=np.inf
            for i in np.where(warm)[0]:
                for j in np.where(~warm)[0]:
                    rad=qlevel*(d[i]+d[j])+L*abs(t[j]-t[i])
                    lo=max(lo,y[i]-y[j]-rad)
                    hi=min(hi,y[i]-y[j]+rad)
            ok=(L+1e-10>=lmin and lo<=hi+1e-9)
            drift.append(dict(q=qlevel,L=L,L_same=lmin,L_geodesy=lgeo,L_zero=lzero,
                    feasible=int(ok),low_U=lo*SCALE if ok else None,high_U=hi*SCALE if ok else None))
    write('bias_envelope',drift)
    # Largest absolute bias sensitivity for any L-Lipschitz function = earth-mover norm.
    lever=[]; dates=[]
    for name,rr in [('published',q),('linear',blend)]:
        w=p-rr
        lever.append(dict(weighting=name,time_sensitivity_days=w@t,max_drift_days=np.abs(np.cumsum(w)[:-1])@np.diff(t),
                              local2_weight=rr[group==2].sum(),local2_minus_local1=(q2-q0)@y,u_change=np.linalg.norm((q2-q0)@S)))
        dates.extend(dict(weighting=name,date=D[i],days=t[i],remote_weight=p[i],local_weight=rr[i],difference=w[i])for i in range(len(w)))
        print(name,'t lever',w@t,'Lipschitz days',np.abs(np.cumsum(w)[:-1])@np.diff(t))
    write('levers',lever)
    write('date_weights',dates)
    print('thresholds',critical(2),critical(2,U0/SCALE),critical(2,0.))
    require(round(main['U'],1)==3918.1 and round(main['u'],1)==2.6,'published rounding')
if __name__=='__main__':estimates()
