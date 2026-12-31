"""Render the static coordinate-grid preview; not part of the mathematical proof."""
from pathlib import Path
import tempfile,subprocess,os
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(dir=root) as tmp:
    env=dict(os.environ,INKSCAPE_PROFILE_DIR=tmp)
    subprocess.run(['inkscape',str(root/'figure.svg'),'--export-type=png','--export-filename='+str(root/'figure-1.png')],env=env,check=True)
