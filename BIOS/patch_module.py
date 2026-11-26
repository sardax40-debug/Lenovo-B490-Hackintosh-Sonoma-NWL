#!/usr/bin/env python3
"""Offline patch for the exact H1ET85WW PE32 body; never writes hardware."""
import argparse, hashlib
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('original',type=Path); p.add_argument('output',type=Path); a=p.parse_args()
b=bytearray(a.original.read_bytes())
assert hashlib.sha256(b).hexdigest()=='ec8de3790d631ca1eb8d7a4177b6fa96d532b1c6f2d6916b96d3da830313a5d8', 'Wrong input module'
assert b[0xc4d:0xc55]==bytes.fromhex('488bcde853feffff')
b[0xc4d:0xc55]=bytes.fromhex('e985000000909090')
assert hashlib.sha256(b).hexdigest()=='ecdf2a77c2bf2f68f411787bcef6de0e472c1d0b9b2bbe64cb67cf5fa5cb6701'
with a.output.open('xb') as f: f.write(b)
print('Patch verified:',a.output)
