"""Run the candidate graph checks. Does not modify approved QA or previews."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parent
REQUIRED = {'base_color', 'normal', 'height', 'roughness', 'metallic', 'ao'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(engine, graph):
    def run(*args):
        return subprocess.run([engine, '--threads', '2', *args], check=True,
                              capture_output=True, text=True).stdout

    def bake(name, size, *options):
        folder = temp / name
        run(*options, graph, '--pbr', str(size), str(size), folder)
        maps = {}
        for path in sorted(folder.glob('*.png')):
            if path.stem.startswith('preview'):
                continue
            with Image.open(path) as image:
                image.load()
                if image.size != (size, size):
                    raise ValueError(f'Unexpected dimensions for {path}')
            maps[path.stem] = digest(path)
        if not REQUIRED <= maps.keys():
            raise ValueError(f'Missing maps: {REQUIRED - maps.keys()}')
        return maps

    source = graph.read_text()
    seed = int(re.search(r'\bseed\s*:\s*int\s*=\s*(\d+)', source)[1])
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        full = bake('full', 1024)
        a = bake('a', 256)
        b = bake('b', 256)
        other = bake('other', 256, '--set', f'seed={seed+1}')
        # Exercise one exposed numeric control at the farther end of its range.
        match = re.search(r'^\s*(\w+)\s*:\s*number\s+([0-9.]+?)\.\.([0-9.]+)\s*=\s*([0-9.]+)',
                          source, re.MULTILINE)
        if not match:
            raise ValueError(f'No numeric control found for {graph}')
        key, low, high, default = match.groups()
        value = high if float(default) < (float(low) + float(high)) / 2 else low
        control = f'{key}={value}'
        normal = bake('normal', 512)
        edited = bake('edited', 512, '--set', control)
        if normal.keys() != full.keys() or edited.keys() != normal.keys() or edited == normal:
            raise ValueError(f'Check {control} for {graph}')
        seams = json.loads(run(graph, '--seams', '512', '--json'))['seams']
        if not seams or any(row['cut'] for row in seams):
            raise ValueError(f'Check seams for {graph}')
        if a != b or a == other or full.keys() != a.keys() or a.keys() != other.keys():
            raise ValueError(f'Check repeatability and seed for {graph}')
        return dict(graph_sha256=digest(graph), maps_1024=sorted(full),
                    repeat_256=True, seed_changes_256=[k for k in a if a[k] != other[k]],
                    seam_cuts_512=0, control=control,
                    changed_512=[k for k in normal if normal[k] != edited[k]])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('engine', type=Path)
    parser.add_argument('materials', nargs='*', help='Study IDs, default all')
    args = parser.parse_args()
    names = args.materials or sorted(p.parent.name for p in ROOT.glob('*/material.matdesk'))
    for name in names:
        graph = ROOT / name / 'material.matdesk'
        result = check(args.engine.resolve(), graph)
        print(json.dumps({name: result}), flush=True)
