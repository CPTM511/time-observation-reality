"""Double-precision local conditioning only. gas_exact.py is the validation."""
from pathlib import Path
import numpy as np,json
j=np.array(json.loads(Path(__file__).with_name('gas_exact.json').read_text())['base_jac'],float)
print(json.dumps(dict(type='synthetic local numerical diagnostic',
    singular_values=np.linalg.svd(j,compute_uv=False).tolist(),
    condition=float(np.linalg.cond(j)),row_normalized=float(np.linalg.cond(j/np.linalg.norm(j,axis=1)[:,None]))),indent=2))
