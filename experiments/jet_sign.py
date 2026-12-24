"""Direct checks of the sign-symmetry construction for unknown flux and arbitrary nonnegative images.
The sky coordinates, templates, support boxes and noise weighting are retrospective for this event.
"""
from jet_audit import *
def grid_xy(k,R,h=.125):
    X=np.linspace(-R,R,round(2*R/h)+1)
    Y=np.linspace(-R/2,R/2,round(R/h)+1)
    return np.exp(1j*np.outer(X,k[:,0])),np.exp(1j*np.outer(k[:,1],Y))
def spread(k,R,coeff,g,frm,snr,amp,cap,mode):
    x,y=frm
    # maximum over a pure point profile or zero intensity
    b=abs(coeff)*cap/amp
    weights=coeff*snr[g]*cap/amp
    cross=((x*weights[None,:])@y).real
    h=2*R/(len(x)-1)
    gap=(abs(weights)@(k**2).sum(1))*h*h/8
    B2=(np.bincount(g,weights=b)**2).sum()
    s0=snr@snr
    return s0+max(0.,B2-2*(cross.min()-gap)+1e-6)
def response(R,cap=150):
    j=read('jet_union'+str(R))
    M=[rebuild(R,e) for e in j['rows']]
    D={};h=.125;t=math.sqrt(2*math.log(20))
    for i,(k,y,w,f,amp,a)in enumerate(data):
        L=grid_xy(k,R,h)
        for mode in ('row','scan','day'):
            g=clusters(a,mode)
            val=[]
            for pair in M:
                v=pair[i]
                x=np.bincount(g,weights=(v*y).real)
                u=spread(k,R,v,g,L,x,amp,cap,mode)
                val.append([x.sum(),u])
            D[i,mode]=np.array(val)
        del L
    out={}
    for mode in ('row','scan','day'):
        p=D[0,mode]+D[1,mode]
        flux=read('jet_flux')
        hi=[next(r for r in flux[str((R,i,mode))]if r['p']==1 and r['gamma']==.75)for i in (0,1)]
        z=p[:,0]/np.sqrt(p[:,1])
        out[mode]=dict(scores=z.tolist(),lowest=z.min(),cap=cap,upper_guards=hi,
                      passes=bool(min(z)>t and max(e['cap']for e in hi)<cap))
    return out
if __name__=='__main__':print(json.dumps({R:response(R)for R in (4,6)}))
