"""Generate the author's exact vector diagram and rasterize it for the web."""
import subprocess,sys
subprocess.run([sys.executable,'-B','figure.py'],check=True)
subprocess.run(['pdftoppm','-png','-singlefile','-r','192','figures/double-class.pdf','figure-1'],check=True)
