"""Output helper. Finite-dimensional mathematical models unless noted."""
from pathlib import Path
import csv
import numpy as np
root=Path(__file__).resolve().parent
out=root/'results';out.mkdir(exist_ok=True)
def write(name,cols,rows):
    cols=cols.split()
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(cols)
        for r in rows:
            assert len(r)==len(cols)
            w.writerow([format(x,'.12g')if isinstance(x,(float,np.floating)) else x for x in r])
    print(name,len(rows),flush=True)
