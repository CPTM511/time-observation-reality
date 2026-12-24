"""Extract only the experimental data from Kurmapu et al., Zenodo 7697376.
Pass the downloaded codes_and_data.zip and an output folder to reproduce the
import. No notebook or serialized object from the archive is executed.
"""
from pathlib import Path
import sys,zipfile,hashlib,io,pickletools
from scipy.io import loadmat
import numpy as np


def check(condition,label):
    if not condition:raise ValueError(label)


def parse_serialized_arrays(payload):
    # Archive-specific reader of byte literals. No pickle.load or np.load.
    check(payload[:8]==b'\x93NUMPY\x01\x00','numpy format')
    header=10+int.from_bytes(payload[8:10],'little')
    b=[]
    for op,a,_ in pickletools.genops(payload[header:]):
        if type(a)==bytes and len(a)>=4:b.append(a)
        if type(a)==str and (len(a)>60 or (len(a)==4 and a.endswith('\x00'))):
            b.append(a.encode('latin1'))
    check(len(b)==108,'literal count')
    for q in range(0,len(b),4):
        k,ar,bits,probs=b[q:q+4]
        setting=int.from_bytes(k,'little')
        check(setting==q//4,'order')
        yield setting,np.frombuffer(ar,'<f8'),np.frombuffer(bits,'<i4'),np.frombuffer(probs,'<i8')


def import_rows(mat,meas,folder):
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    checksum=hashlib.sha256(mat).hexdigest()
    check(checksum=='59d9785422fdb383dc18c62884e9fc28b656f2c22d6692357a18465fc4b98aee','raw file checksum')
    data=loadmat(io.BytesIO(mat))['data'][0]
    check(len(data)==8,'time count')
    bases=[];n=0;shots=0
    for time,rows in enumerate(data):
        check(np.array_equal(np.arange(27),rows[:,0]),'raw settings')
        dirs=[]
        for k,a,s,f in parse_serialized_arrays(meas[time]):
            v,c=np.unique(rows[k,1:],return_counts=True)
            check(np.array_equal(v,s) and np.array_equal(c,f),(time,k))
            check(v.min()>=0 and v.max()<2**20,'bit labels')
            check(len(a)==20 and np.array_equal(a,np.resize(a[:3],20)),'basis')
            dirs.append(''.join({0:'X',1:'Y',2:'Z',-1:'y',-2:'z'}[x]for x in a))
            n+=1;shots+=int(f.sum())
        if time==0:bases=dirs
        check(dirs==bases,'common settings')
    check(len(set(s[:3].upper()for s in bases))==27,'basis coverage')
    print('Matched',n,'complete histograms and',shots,'20-bit shots')
    print('Per setting', [a.shape[1]-1 for a in data])
    print('SHA-256',checksum)
    (folder/'data_20.mat').write_bytes(mat)
    (folder/'settings.txt').write_text('\n'.join(bases)+'\n',encoding='ascii')


if __name__=='__main__':
    name,folder=sys.argv[1:]
    with zipfile.ZipFile(name) as z:
        prefix='codes_and_data/tomography_data/'
        import_rows(z.read(prefix+'data_20.mat'),
                    [z.read(prefix+f'experiment/measurements/measurements_20_{t}.npy') for t in range(8)],folder)
