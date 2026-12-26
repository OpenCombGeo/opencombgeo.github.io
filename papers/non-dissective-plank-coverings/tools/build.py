"""Build the manuscript from its checked-in inputs (three pdfLaTeX passes)."""
from pathlib import Path
import os,sys,shutil,subprocess,hashlib
root=Path(__file__).resolve().parents[1]; out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
if any(out.iterdir()): raise SystemExit("Choose an empty output directory.")
for nm in ["paper.tex","opencombgeo-journal.sty","slope-sweep.pdf"]:
 shutil.copyfile(root/nm,out/nm)
env=os.environ|{"SOURCE_DATE_EPOCH":"1797897600","FORCE_SOURCE_DATE":"1","TZ":"UTC","LC_ALL":"C.UTF-8"}
if env.get("OCG_TEX_FORMAT_DIR"):
 fmt=Path(env["OCG_TEX_FORMAT_DIR"]).resolve();assert (fmt/"pdflatex.fmt").is_file()
 env.update(TEXFORMATS=str(fmt)+":",TEXMF="{"+str(out)+","+str(fmt)+",/etc/texmf,/usr/share/texmf,/usr/share/texlive/texmf-dist}")
if env.get("OCG_PDFTEX_MAP"):
 mp=Path(env["OCG_PDFTEX_MAP"]).resolve();shutil.copyfile(mp,out/"pdftex.map")
 env["TEXFONTMAPS"]=str(out)+":/usr/share/texmf/fonts/map//:/usr/share/texlive/texmf-dist/fonts/map//:"
for n in range(3):
 res=subprocess.run(["pdflatex","-no-shell-escape","-file-line-error","-halt-on-error","-interaction=nonstopmode","paper.tex"],env=env,cwd=out,capture_output=True)
 (out/f"pass-{n+1}.log").write_bytes(res.stdout+res.stderr)
 if res.returncode:
  print((res.stdout+res.stderr).decode(errors="replace")[-3500:]);sys.exit(res.returncode)
print("PDF",hashlib.sha256((out/"paper.pdf").read_bytes()).hexdigest())
