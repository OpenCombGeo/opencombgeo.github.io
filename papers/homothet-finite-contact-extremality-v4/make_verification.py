"""Reproduce the public verification archive from exact source scripts."""
from pathlib import Path
import zipfile,hashlib
root=Path(__file__).resolve().parent
scripts=sorted((root/'code').glob('*.py'))
pins={'independent_strict_type_checker.py': 'd26ee73688d9fe498b7310f0523c68a718c36bf15d25684342e9aa59035ede8a', 'integer_sieve.py': 'c1712ac23bdcf85b9ea3d4420e1c5ce1b552e0345feb91ec822fc3d1341cdedf', 'n10_certificate_strict.py': '2daef10c9045330b60622d985ad19a8257732d354e3bcae4e6d397df20f5ffcd', 'n10_cuts_corrected.py': '129d705c5c50dfa5f7661d007662e8126fa19f63dd6a482912deca6b784277f8', 'n10_verify_fixed_body_strict.py': '99798e73f8b6eec56676f12906cf1c79a2a333f09e2531590908614b37c14341', 'n10_witness_strict.py': '6fc16be44d167050a7a2902ae9bdd60549730ebbcae7c0df1e1afa31d852df88', 'postfilters.py': '61ac9a3710c104efa61a756904f0ee3e9aee5d2d82fa467cc3a7f58bc6d9f9cb', 'replay.py': 'a28e76eca4d6788198972a9088e835ae56dae30152d364a5358224d35f10f996', 'ring_check.py': '277edb6dc3e147c91a6190bdd02e18cea453a7b42bdaf7412eb6861a58c7c8e1', 'thirteen_witness.py': '13c775f269d757941a03ea86e0ca2eaa2090c98b9418d6b662301354def205c7', 'verify_n10_rational_example.py': 'a32b18b5d006fce77d93842f6cfee5de4447b3183efea263dd5b7a4c9a186c7e', 'verify_profile.py': '9c9b5462d0ed789c19b43ced5d5cee22d5ebc2884996e408d92f2e7a853a5d9d'}
if not __debug__: raise RuntimeError('Assertions required')
assert {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in scripts}==pins
assert not any(p.is_symlink() for p in scripts)
archive=root/'verification.zip'
data={'README.md':(root/'VERIFICATION-README.md').read_bytes(),**{p.name:p.read_bytes() for p in scripts}}
data['SHA256SUMS.txt']=''.join(hashlib.sha256(data[n]).hexdigest()+'  '+n+'\n' for n in sorted(data)).encode()
with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in sorted(data):
        info=zipfile.ZipInfo(name,(2027,1,2,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
        z.writestr(info,data[name])
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print(archive.name,len(archive.read_bytes()),hashlib.sha256(archive.read_bytes()).hexdigest())
