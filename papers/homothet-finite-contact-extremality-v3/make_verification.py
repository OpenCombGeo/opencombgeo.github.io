"""Reproduce the public verification archive from exact source scripts."""
from pathlib import Path
import zipfile,hashlib
root=Path(__file__).resolve().parent
scripts=sorted((root/'code').glob('*.py'))
archive=root/'verification.zip'
data={'README.md':(root/'VERIFICATION-README.md').read_bytes(),**{p.name:p.read_bytes() for p in scripts}}
data['SHA256SUMS.txt']=''.join(hashlib.sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in sorted(data):
        info=zipfile.ZipInfo(name,(2026,12,30,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
        z.writestr(info,data[name])
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print(archive.name,len(archive.read_bytes()),hashlib.sha256(archive.read_bytes()).hexdigest())
