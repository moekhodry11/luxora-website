"""Turns the PNG renders into the WebP pictures the page uses. python3 pack.py <folder with the renders>
A trace of grain keeps the dark gradients from showing steps."""
import os, sys
import numpy as np
from PIL import Image

src = sys.argv[1]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'img')
rng = np.random.default_rng(1)
jobs = [(f'room_{l}_{s}', f'room-{l}-{s}', .9, 88) for s in ('land', 'port') for l in ('base', 'strip', 'pendant', 'lamp')]
jobs += [('lock', 'lock', 1, 94), ('cylinder', 'cylinder', 1, 94), ('gate', 'gate', 1, 92), ('strip', 'strip', .5, 92), ('switch', 'switch', .5, 92),
         ('light_warm', 'light-warm', .9, 90), ('light_cool', 'light-cool', .9, 90)]
for a, b, grain, q in jobs:
    p = os.path.join(src, a + '.png')
    if not os.path.exists(p):
        print('missing', a)
        continue
    x = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
    lit = x.max(axis=2, keepdims=True) > 0   # pure black stays pure black, so an added light never greys the room
    x = x + rng.normal(0, grain, x.shape[:2] + (1,)) * lit
    f = os.path.join(out, b + '.webp')
    Image.fromarray(np.clip(x + .5, 0, 255).astype(np.uint8)).save(f, quality=q, method=6)
    print(b, os.path.getsize(f) // 1024, 'KB')
