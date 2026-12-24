"""Certified intervals for contiguous-block entropies of sizes 1 to K.
Run with sibling folder a-geometry in PYTHONPATH. No Monte Carlo."""
from spectrum import solve
from pathlib import Path
from time import perf_counter
import sys
def main(K,path):
    start=perf_counter()
    with path.open('w',encoding='utf-8') as f:
        for n in range(1,K+1):
            s=solve(n)
            f.write(f'{n}\t{s.str(40)}\n')
            if n%16==0 or n==K:
                f.flush()
                print(n,s.str(14),round(perf_counter()-start,3),flush=True)
if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 256,Path(__file__).parent/'results'/'block.tsv')
