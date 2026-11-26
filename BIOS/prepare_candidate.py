#!/usr/bin/env python3
"""Combine a verified official reconstructed volume with a local BIOS backup. Offline only."""
import argparse, hashlib
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('official',type=Path); p.add_argument('patched',type=Path); p.add_argument('backup',type=Path); p.add_argument('output',type=Path); a=p.parse_args()
o,m,b=[x.read_bytes() for x in (a.official,a.patched,a.backup)]
h=lambda x:hashlib.sha256(x).hexdigest()
assert len(o)==len(m)==len(b)==0x400000
assert h(o)=='2a286eb7d7a66d19d1b22b7e575233ea9755de0633c700ec4915d6e6d473e683'
assert h(m)=='d73eb5af5d8cefe16441099b6a2f9653e09f236704fc99173ceba0692b64bbd3'
lo,hi=0x20000,0x2ab000
assert o[:lo]==m[:lo] and o[hi:]==m[hi:]
assert b[lo:hi]==o[lo:hi], 'Local volume differs; stop'
c=b[:lo]+m[lo:hi]+b[hi:]
with a.output.open('xb') as f:f.write(c)
print(h(c),a.output)
