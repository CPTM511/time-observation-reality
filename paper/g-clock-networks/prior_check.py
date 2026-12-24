"""Crosswalk to Brecheteau CHRONON-1 Stage 00, doi:10.5281/zenodo.18300382.
Read archived tables as text without executing any third-party code.
Test dispersion magnitudes, not the author's complete pipeline, CIs, or intentions.
"""
import json
from compare_io import *
from windows import daily
def read(label):
    return list(csv.DictReader((OUT/(label+'.tsv')).read_text().splitlines(),delimiter='\t'))
def main():
    p=Path(os.getenv('OPEN_CLOCK_DATA',HERE/'inputs'))
    file=p/'18300382-stage00_artifacts.zip'
    check(sha256(file.read_bytes()).hexdigest()=='83b4e81231a266aa1c1cbfda1f8aac57b572062585b9608007f1886a5601d1f6','tables zip')
    manifest=json.loads((p/'18300382-manifest.json').read_text())
    z=ZipFile(file)
    def parse(name):
        target='tables/'+name+'.tex'
        raw=z.read(next(n for n in z.namelist()if n.endswith('/'+target)))
        check(sha256(raw).hexdigest()==next(e['hash']for e in manifest if e['file']==target),target)
        tab={}
        for s in raw.decode().splitlines():
            if s.startswith(('INRIM','PTB')):
                terms=s.replace('\\','').strip().split(' & ')
                nodes=terms[0].split('-')
                indices=[NAMES[l]for l in nodes]
                key='-'.join(sorted(indices))
                # Convert the cyclic direction from author label order to ours.
                sign=(-1)**sum(x>y for x,y in itertools.combinations(indices,2))
                tab[key]=(sign,list(map(float,terms[1:])))
        check(len(tab)==10,target)
        return tab
    sd=parse('run00_sanity');cm=parse('method_comparison');res=parse('triangles_results')
    days=read('by_day');out=[]
    for v in read('integer_check'):
        if v['year']!='2022':continue
        tag=v['cycle'];sg,emp=sd[tag]
        check(int(cm[tag][1][3])==int(v['n']),'N intersection')
        m=res[tag][1][0]
        check(m==cm[tag][1][1],'reported run00')
        # In units 1e-17, population std and sample std agree at stated print precision.
        file_sd=float(v['std_file_signs'])/10;orient_sd=float(v['std'])/10
        n=int(v['n'])
        peak=float(v['peak'])/10
        match=abs(emp[0]-file_sd)<.05
        daily_mean=np.mean([float(e['mean'])for e in days if e['cycle']==tag and e['year']=='2022'])*sg/10
        out.append(dict(cycle=tag,n=n,published_dispersion=emp[0],file_sum_dispersion=file_sd,
            oriented_dispersion=orient_sd,match_file_signs=int(match),
            match_sample=int(abs(emp[0]-file_sd*np.sqrt(n/(n-1)))<.05),
            match_oriented=int(abs(emp[0]-orient_sd)<.05),illustrative_run00=m,
            avg_equal_days=daily_mean,peak_literal=peak,exceeds_abs_convex_bound=int(abs(m)-.005>peak+1e-8)))
    z.close()
    for k in ('match_file_signs','match_sample','match_oriented','exceeds_abs_convex_bound'):
        print(k,sum(a[k]for a in out))
    store('prior_comparison',out)
if __name__=='__main__':main()
