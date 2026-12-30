from pathlib import Path
import zipfile
D=Path(__file__).parent
files=['counterexample-19-5-5.json','unsat-certificates-19-5-5.json','verify.py','witness-table.hex','VERIFICATION-README.md']
with zipfile.ZipFile(D/'verification.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for name in sorted(files):
  i=zipfile.ZipInfo(name,(2026,12,30,0,0,0));i.external_attr=0o100644<<16;i.compress_type=zipfile.ZIP_DEFLATED
  z.writestr(i,(D/name).read_bytes())
