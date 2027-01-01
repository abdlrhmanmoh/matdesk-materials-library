"""Validate and render a material library against a pinned Matdesk release."""
import argparse, concurrent.futures, json, os, subprocess, time, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
ROOT=Path(__file__).resolve().parent.parent
p=argparse.ArgumentParser()
p.add_argument('--engine',required=True,type=Path)
p.add_argument('--size',type=int,default=1024)
p.add_argument('--jobs',type=int,default=3)
args=p.parse_args()
engine=args.engine.resolve()
catalog=json.loads((ROOT/'catalog.json').read_text())
def run(mat):
    d=ROOT/mat['path']; graph=d/mat['graph']; start=time.monotonic()
    prefix=[str(engine),'--threads','2','--error-format','json']
    def call(cmd): return subprocess.run(prefix+cmd,capture_output=True,text=True,check=True,timeout=180)
    try:
        info=json.loads(call([str(graph),'--interface','--json']).stdout)
        assert len(info['inputs'])==0
        outputs={x['name'] for x in info['outputs']}
        assert {'height','normal','ao','base_color','roughness','metallic'} <= outputs
        with tempfile.TemporaryDirectory(prefix='matdesk-qa-') as temp:
            tmp=Path(temp)
            call([str(graph),'--pbr',str(args.size),str(args.size),str(tmp/'maps')])
            maps={}
            for name in ['base_color','roughness','metallic','height','normal','ao']:
                f=tmp/'maps'/f'{name}.png'
                with Image.open(f) as im:
                    assert im.size==(args.size,args.size)
                    im.load()
                    maps[name]={'size':list(im.size),'extrema':im.getextrema(),'mode':im.mode}
            # Preview actual Matdesk rendering, not a synthesized product image.
            call([str(graph),'--view','sphere','640',str(tmp/'sphere.png')])
            call([str(graph),'--view','flat','448',str(tmp/'flat.png')])
            with Image.open(tmp/'sphere.png') as im: im.convert('RGB').save(d/'preview.webp',quality=88,method=6)
            with Image.open(tmp/'flat.png') as im: im.convert('RGB').save(d/'flat.webp',quality=85,method=6)
        result={'id':mat['id'],'status':'pass','duration_s':round(time.monotonic()-start,2),'maps':maps,'parameters':info['parameters']}
    except Exception as e:
        result={'id':mat['id'],'status':'fail','error':str(e),'stderr':getattr(e,'stderr',None)}
    print(result['id'],result['status'],result.get('duration_s'),result.get('stderr'),flush=True)
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool: results=list(pool.map(run,catalog))
(ROOT/'qa'/'batch01.json').write_text(json.dumps(results,indent=2)+'\n')
passed=[r for r in results if r['status']=='pass']
if passed:
    w,h=360,267; cols=3; rows=(len(passed)+cols-1)//cols
    out=Image.new('RGB',(cols*w,rows*h),(18,22,25)); draw=ImageDraw.Draw(out)
    for i,result in enumerate(passed):
        m=next(x for x in catalog if x['id']==result['id']); d=ROOT/m['path']; x=(i%cols)*w;y=(i//cols)*h
        with Image.open(d/'preview.webp') as im: out.paste(ImageOps.contain(im,(230,230)),(x+3,y+3))
        with Image.open(d/'flat.webp') as im: out.paste(ImageOps.contain(im,(120,120)),(x+235,y+72))
        draw.text((x+12,y+241),m['name'],fill='white')
    out.save(ROOT/'qa'/'contact-sheet.webp',quality=92)
print(f'{len(passed)}/{len(results)} passed')
raise SystemExit(0 if len(passed)==len(results) else 1)
