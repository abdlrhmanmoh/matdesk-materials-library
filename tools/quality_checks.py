"""Supplemental measured tiling and deterministic parameter-edit checks."""
import argparse, concurrent.futures, hashlib, json, subprocess, tempfile
from pathlib import Path
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
p=argparse.ArgumentParser();p.add_argument('--engine',type=Path,required=True);p.add_argument('--jobs',type=int,default=3)
a=p.parse_args(); E=a.engine.resolve()
def check(m):
    g=ROOT/m['path']/m['graph']
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        def export(target,overrides=[]):
            subprocess.run([str(E),'--threads','2',*overrides,str(g),'--pbr','512','512',str(p/target)],check=True,capture_output=True,timeout=120)
        export('a');export('repeat');export('edit',['--set','seed=71'])
        stat={};det=True;changed=0
        for name in ['base_color','roughness','height','normal','ao','metallic']:
            f=p/'a'/f'{name}.png';b=p/'repeat'/f'{name}.png';edit=p/'edit'/f'{name}.png'
            det &= f.read_bytes()==b.read_bytes()
            changed += f.read_bytes()!=edit.read_bytes()
            x=np.asarray(Image.open(f)).astype(float)
            seamx=np.mean(abs(x[:,0]-x[:,-1]));seamy=np.mean(abs(x[0]-x[-1]))
            step=np.diff(x,axis=1);stepy=np.diff(x,axis=0)
            dx=np.mean(abs(step));dy=np.mean(abs(stepy))
            stat[name]=[round(float(seamx/(dx+1e-8)),2),round(float(seamy/(dy+1e-8)),2)]
        r={'id':m['id'],'deterministic':bool(det),'maps_changed_seed':changed,'seam_to_mean_adjacent_ratio_xy':stat}
        print(r,flush=True); return r
with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as ex:
    out=list(ex.map(check,json.loads((ROOT/'catalog.json').read_text())))
(ROOT/'qa'/'quality01.json').write_text(json.dumps(out,indent=2)+'\n')
