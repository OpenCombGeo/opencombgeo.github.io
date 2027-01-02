"""Reproduce the two exact checks and build the standalone v2 archive."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib, sys, subprocess
P=Path(__file__).resolve().parent
if not __debug__: raise RuntimeError('Assertions required')
checks=['subdivision-odd-length-exact-certificate.py','three-edge-checks.py']
outputs=[]
for n in checks:
    run=subprocess.run([sys.executable,'-I','-B',str(P/n)],capture_output=True,check=True)
    assert not run.stderr
    outputs.append(run.stdout)
data={n:(P/n).read_bytes() for n in checks+['verification.txt']}
assert b''.join(outputs)==data['verification.txt']
data['README.md']=(P/'VERIFICATION-README.md').read_bytes()
data['SHA256SUMS.txt']=''.join(hashlib.sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
with ZipFile(P/'verification.zip','x') as out:
    for n,b in sorted(data.items()):
        z=ZipInfo(n,(2027,1,2,0,0,0)); z.compress_type=ZIP_DEFLATED; z.external_attr=0o100644<<16
        out.writestr(z,b,compresslevel=9)
