"""Compute microscopic spin evolution with one- & two-body terms only.
The constants in the source archive admit more than one convention. Compare
directly to archived states before using a convention for inference.
"""
import numpy as np
from pathlib import Path
from scipy.special import jv
from scipy.io import loadmat
import sys,subprocess,tempfile,hashlib,zipfile,io,json

size=20;sub=2**19;initial=349525
ix=np.arange(sub,dtype=np.int32)
indices=ix+sub*(np.bitwise_count(ix)%2).astype(np.int32)
checksum='45f130feb45df10dc3b0aa10105737f155bb235d4de78283a8f78876bbad1f8b'


def check(flag,message):
    if not flag:raise ArithmeticError(message)


def only_three(psi):
    # State vector ordered by integer, bit 0 in the tables = leftmost bit.
    r=[]
    for k in range(18):
        view=psi.reshape(1<<k,8,1<<(17-k)).transpose(1,0,2).reshape(8,-1)
        r.append(view@view.conj().T)
    return np.array(r)


def archive(ideal,folder):
    p=Path(folder);p.mkdir(exist_ok=True,parents=True)
    check(hashlib.sha256(ideal).hexdigest()==checksum,'ideal file checksum')
    d=loadmat(io.BytesIO(ideal))
    times=d['time_vec'].ravel()
    states=d['state'].T
    check(states.shape==(8,2**20)and states[0,initial]==1,'dimensions')
    check(np.allclose(times,.0005*np.arange(8),rtol=0,atol=1e-14),'times')
    p_even=np.sum(abs(states[:,indices])**2,axis=1)
    p_ten=np.sum(abs(states[:,np.bitwise_count(np.arange(2**20))==10])**2,axis=1)
    check(np.max(abs(1-p_even))<1e-9,'parity')
    d0=dict(B=float(d['B'][0,0]),Bi=d['Bi'].ravel().tolist(),J=d['Jij'].tolist(),
            times=times.tolist(),initial=initial,ten_probability=p_ten.tolist())
    (p/'couplings.json').write_text(json.dumps(d0,indent=2)+'\n')
    triplets=np.stack([only_three(s)for s in states])
    np.save(p/'ideal_marginals.npy',triplets,allow_pickle=False)
    return states


def evolution(execfile,params,times,f=1.,b=1.,scale=2.,flip=False,padding=0):
    J=np.array(params['J'])*scale
    fields=f*params['B']+b*np.array(params['Bi'])
    if flip:fields=fields[::-1];J=J[::-1,::-1]
    R=(np.abs(fields).sum()+np.abs(np.triu(J,1)).sum())*1.000000001
    # Tail is checked using the exponential generating function of J_n.
    z=R*np.max(times);m=int(z+14*(1+z)**(1/3)+38+padding)
    s=np.arccosh((m+1)/z)
    tail=2*np.exp(z*np.sinh(s)-s*(m+1))/(1-np.exp(-s))
    check(tail<1e-16,('enlarge degree',m,tail))
    n=np.arange(m+1)
    a=2*(1.-2*((n//2)%2))
    a[0]=1.
    a[n%2==1]*=-1
    coef=a[:,None]*jv(n[:,None],R*np.array(times)[None,:])
    header=np.array([initial,m,len(times),R])
    with tempfile.TemporaryDirectory()as td:
        src=Path(td)/'in';dst=Path(td)/'out'
        np.concatenate((header,fields,J.ravel(),coef.ravel())).astype('float64').tofile(src)
        subprocess.run([str(Path(execfile).resolve()),str(src),str(dst)],check=True)
        v=np.fromfile(dst,dtype='float64').reshape(len(times),2,sub)
    st=v[:,0,:]+1j*v[:,1,:]
    check(np.max(abs(np.sum(abs(st)**2,axis=1)-1))<1e-8,'norm')
    return st,m,tail


def compare(exe,folder,states,full=False,options=None):
    p=Path(folder);params=json.loads((p/'couplings.json').read_text())
    times=params['times'][1:]if full else params['times'][1:2]
    y=states[1:len(times)+1,indices]
    for op in options or [{}]:
        x,m,bound=evolution(exe,params,times,**op)
        overlap=np.sum(y.conj()*x,axis=1)
        phase=overlap/np.abs(overlap)
        err=np.linalg.norm(x-y,axis=1)
        invariant=np.linalg.norm(x-y*phase[:,None],axis=1)
        print('Params',op,'degree',m,'series tail',bound,'error',err,'phase independent',invariant,flush=True)


if __name__=='__main__':
    package,exe,folder=sys.argv[1:4]
    with zipfile.ZipFile(package)as z:
        states=archive(z.read('codes_and_data/tomography_data/evolution_M20_take1_neelDN.mat'),folder)
    compare(exe,folder,states,True)
