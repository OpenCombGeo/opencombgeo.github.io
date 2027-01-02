"""Replay the three-fold spanning checks and reproduce the verification archive."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib, sys, subprocess, io

P = Path(__file__).resolve().parent
PINS = {
    "README.md": "f9640a84db2270a77168d65a60a87b5909c856aa1f765dd901dfae49093f2520",
    "dense.cpp": "620bc57702f2c0a0652ec400254c0897a78ef7fef6e7946f2d8553db18287459",
    "rare.cpp": "40c8ee70ce6e100299bef01aebe2edc06ac75cdbeecb8a05994124e99d1fa06e",
    "sparse.cpp": "10cd693aaa3d09636c6125a829d7b92b9152860898c5b2af44f1e6d743fb229c",
    "verify.py": "69a1687569d42789be2cffda158215179af8cde49374d0815d78dff2bd4cced1"
}
def local(n):
    return 'VERIFICATION-README.md' if n=='README.md' else n

def payload():
    data = {}
    for n,h in PINS.items():
        f=P/local(n)
        if f.is_symlink() or not f.is_file(): raise ValueError(f)
        data[n]=f.read_bytes()
        if hashlib.sha256(data[n]).hexdigest()!=h: raise ValueError(f)
    data['SHA256SUMS.txt']=''.join(PINS[n]+'  '+n+'\n' for n in sorted(PINS)).encode()
    stream=io.BytesIO()
    with ZipFile(stream,'w') as out:
        for n,b in sorted(data.items()):
            z=ZipInfo(n,(2027,1,2,0,0,0)); z.compress_type=ZIP_DEFLATED; z.external_attr=0o100644<<16
            out.writestr(z,b,compresslevel=9)
    with ZipFile(stream) as z:
        if z.namelist()!=sorted(data) or any(z.read(n)!=b for n,b in data.items()):
            raise ValueError('Verification archive mismatch')
    return stream.getvalue()

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    expected=payload()
    run=subprocess.run([sys.executable,'-I','-B',str(P/'verify.py')],stdout=subprocess.PIPE,check=True)
    if run.stdout.splitlines()[-1]!=b'ALL CHECKS PASSED' or payload()!=expected:
        raise RuntimeError('Verification failed')
    with (P/'verification.zip').open('xb') as f: f.write(expected)
    print('ALL CHECKS PASSED',hashlib.sha256(expected).hexdigest())
