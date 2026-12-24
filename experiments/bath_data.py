"""Data for primary reanalysis. Only pos in the target files. Nothing from the archive is executed."""
import bathsource as s
import numpy as np
import h5py, io, hashlib, json
def data():
    files=sorted([f for f in s.contents() if f.filename.startswith(s.PREFIX+'Raw_Data_Fig_1-3/') and f.filename.endswith('.avi_pos.mat')],key=lambda f:f.filename)
    assert len(files)==9 and [int(f.filename.split('_')[-4]) for f in files]==list(range(1,10))
    md=[];arr=[]
    for f in files:
        r=s.get(f,'bathdata.dat',1614732930)
        with h5py.File(io.BytesIO(r))as h:
            a=h['pos'][...].T
        assert a.shape==(360000,3) and np.isfinite(a).all() and (a[:,2]==np.arange(1,360001)).all()
        x=16*a[:,:2]
        md.append(dict(file=f.filename,byte=f.header_offset,size=f.file_size,crc32=f'{f.CRC:08x}',sha256=hashlib.sha256(r).hexdigest(),pxmean=a[:,:2].mean(0).tolist(),nm_sd=x.std(0).tolist(),sd_120s=x.reshape(-1,12000,2).mean(1).std(0).tolist(),nm_mean_10=(x[:36000].mean(0)-x.mean(0)).tolist(),maxjump=np.abs(np.diff(x,axis=0)).max(0).tolist()))
        arr.append(x)
    return np.array(arr),md
def center(a,axis=0,start=0):
    v=a[:,:,axis].copy()
    m=v[:,:start if start else None].mean(1)
    return v[:,start:]-m[:,None]
def encode(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(type(o))
def put(o):
    print(json.dumps(o,default=encode,allow_nan=False,ensure_ascii=False,separators=(',',':')))
if __name__=='__main__':
    put(data()[1])
