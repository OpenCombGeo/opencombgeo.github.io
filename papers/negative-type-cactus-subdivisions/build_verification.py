#!/usr/bin/env python3
"""Build a deterministic verification archive from exact source and replay."""
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from pathlib import Path
import hashlib, subprocess, sys
P=Path(__file__).parent.resolve()
files={'README.md':'VERIFICATION-README.md',
       'subdivision-odd-length-exact-certificate.py':'subdivision-odd-length-exact-certificate.py',
       'verification.txt':'verification.txt'}
p=subprocess.run([sys.executable,'-B',str(P/files['subdivision-odd-length-exact-certificate.py'])],
                 check=True,capture_output=True)
assert p.stdout==(P/'verification.txt').read_bytes(), 'Certificate replay differs'
def write(z,name,data):
    zi=ZipInfo(name,(2026,12,29,0,0,0));zi.compress_type=ZIP_DEFLATED;zi.external_attr=0o100644<<16
    z.writestr(zi,data,compresslevel=9)
payload={n:(P/src).read_bytes() for n,src in files.items()}
payload['SHA256SUMS.txt']=''.join(hashlib.sha256(b).hexdigest()+'  '+n+'\n' for n,b in sorted(payload.items())).encode()
with ZipFile(P/'verification.zip','w') as z:
    for n,b in sorted(payload.items()):write(z,n,b)
with ZipFile(P/'verification.zip') as z:
    assert z.testzip() is None
    assert {n:z.read(n) for n in z.namelist()}==payload
