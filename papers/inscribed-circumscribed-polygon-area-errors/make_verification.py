"""Deterministic computational supplement; no publication side effects."""
from pathlib import Path
import zipfile,hashlib
root=Path(__file__).resolve().parent
files='VERIFICATION-README.md check_green_exact.py verification.log'.split()
data={f:(root/f).read_bytes() for f in files}
data['SHA256SUMS.txt']=''.join(hashlib.sha256(b).hexdigest()+'  '+n+'\n' for n,b in sorted(data.items())).encode()
with zipfile.ZipFile(root/'verification.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name,payload in sorted(data.items()):
        info=zipfile.ZipInfo(name,(2026,12,30,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
        info.external_attr=(0o100755 if name=='verify.sh' else 0o100644)<<16
        z.writestr(info,payload)
with zipfile.ZipFile(root/'verification.zip') as z:
    assert z.testzip() is None
    assert {n:z.read(n) for n in z.namelist()}==data
