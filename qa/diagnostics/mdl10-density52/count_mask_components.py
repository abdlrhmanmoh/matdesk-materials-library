"""Standalone diagnosis: pip install scipy numpy Pillow; render mask from spangle_regions.matdesk at 512,1024,2048 as 16-bit pngs."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import label
for name in sys.argv[1:]:
    mask = np.asarray(Image.open(name)) > 32767.5
    labels, count = label(mask, structure=[[0,1,0],[1,1,1],[0,1,0]])
    parents=list(range(count+1))
    def root(i):
        while parents[i] != i:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i
    def merge(a,b):
        if a and b:
            parents[root(a)] = root(b)
    for a,b in zip(labels[0],labels[-1]):
        merge(a,b)
    for a,b in zip(labels[:,0],labels[:,-1]):
        merge(a,b)
    components=np.array([root(i) for i in range(count+1)])
    sizes=np.bincount(components[labels].ravel())
    print(name, "wrapped regions:", np.count_nonzero(sizes[1:]), "largest/foreground:", sizes[1:].max()/mask.sum())
