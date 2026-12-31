from pathlib import Path
import zipfile,hashlib
r=Path(__file__).resolve().parent
names=['VERIFICATION-README.md','verify_endpoint.py','verification.log']
manifest=''.join(hashlib.sha256((r/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in names)
with zipfile.ZipFile(r/'verification.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for n in sorted(names+['SHA256SUMS.txt']):
  i=zipfile.ZipInfo(n,(2026,12,31,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16
  z.writestr(i,manifest.encode() if n=='SHA256SUMS.txt' else (r/n).read_bytes())
