"""Deterministic standalone exact certificate archive."""
from pathlib import Path
import hashlib,zipfile
r=Path(__file__).resolve().parent
files={'README.md':(r/'VERIFICATION-README.md').read_bytes(),**{n:(r/n).read_bytes() for n in ('verify_ranks.py','verify_constant.py','verification.log')}}
files['SHA256SUMS.txt']=''.join(hashlib.sha256(files[n]).hexdigest()+'  '+n+'\n' for n in sorted(files)).encode()
with zipfile.ZipFile(r/'verification.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for n in sorted(files):
        i=zipfile.ZipInfo(n,(2026,12,31,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16;z.writestr(i,files[n])
with zipfile.ZipFile(r/'verification.zip') as z:assert z.testzip() is None
print('verification.zip',(r/'verification.zip').stat().st_size,hashlib.sha256((r/'verification.zip').read_bytes()).hexdigest())
