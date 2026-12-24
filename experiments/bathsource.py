"""Read only predeclared public files from a partial copy of the 10.5281/zenodo.19881972 v2 archive. Does not execute embedded content."""
import zipfile,struct,io,zlib,hashlib,json
from pathlib import Path
BASE=Path(__file__).resolve().parent
SIZE=1722278760
PREFIX="Lokesh_IE_Data_V2/"
def contents():
    with zipfile.ZipFile(BASE/"bathend.dat") as zp:
        infos=zp.infolist()
    assert len(infos)==187
    for f in infos:
        f.header_offset+=SIZE-65536
    return infos
def get(f,path,start):
    with open(BASE/path,"rb")as raw:
        assert f.header_offset>=start
        raw.seek(f.header_offset-start)
        header=raw.read(30)
        assert header[:4]==b"PK\x03\x04"
        n,m=struct.unpack_from("<HH",header,26)
        assert raw.read(n).decode("utf-8")==f.filename
        raw.read(m)
        assert f.file_size<=6000000 and f.compress_size<5800000
        b=raw.read(f.compress_size)
    assert len(b)==f.compress_size
    if f.compress_type==8:
        d=zlib.decompressobj(-15)
        c=d.decompress(b,f.file_size+1)
        assert d.eof and not d.unconsumed_tail and not d.unused_data
    else:
        assert f.compress_type==0
        c=b
    assert len(c)==f.file_size and zlib.crc32(c)==f.CRC
    return c
def ref(name):
    f=next(x for x in contents() if x.filename==PREFIX+name)
    r=get(f,*((("bathread.dat",1671507157) if name=='Read_Me.txt' else ("bathinfo.dat",0))))
    return r.decode("utf-8",errors="replace")
