from pathlib import Path
import zipfile
root=Path(__file__).resolve().parent
files=['VERIFICATION-README.md','grid-game-expected.txt','grid_game.cpp']
with zipfile.ZipFile(root/'verification.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in sorted(files):
        info=zipfile.ZipInfo(name,(2026,12,30,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
        info.external_attr=0o100644<<16
        z.writestr(info,(root/name).read_bytes())
with zipfile.ZipFile(root/'verification.zip') as z:
    assert z.testzip() is None
