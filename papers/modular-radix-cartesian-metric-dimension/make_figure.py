"""Generate all formats for the partial-cube illustration and card."""
import subprocess,sys,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
subprocess.run([sys.executable,'-B',str(base/'figures/downset.py')],check=True)
shutil.copyfile(base/'figures/downset.png',base/'figure-1.png')
