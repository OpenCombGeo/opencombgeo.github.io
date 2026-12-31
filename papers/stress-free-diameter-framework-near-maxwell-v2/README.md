# Stress-free diameter frameworks near the Maxwell bound

[PDF (v2)](../../preprints/stress-free-diameter-framework-near-maxwell-v2.pdf) · [Read online (v2)](../../reading/stress-free-diameter-framework-near-maxwell-v2/index.html) · [Overview and history](../../notes/stress-free-diameter-framework-near-maxwell/index.html) · [Source (v2)](https://opencombgeo.github.io/papers/stress-free-diameter-framework-near-maxwell-v2/)

Version 2 adds an exact construction in sufficiently high dimensions. The proof is analytic. The unchanged symbolic checker covers only identities from the first edition for the uniform bound. It does not certify the new theorem or the geometric arguments. Figure 1 illustrates the uniform construction.

## Reproduction

In a disposable copy of this source directory, use Python 3 (SymPy, Matplotlib, lxml), Pandoc, cached Tectonic and the required TeX fonts. Set XDG_CACHE_HOME to a writable populated cache. To use a local Tectonic bundle, set TECTONIC_BUNDLE to its absolute path. Keep paper.aux between commands.

```sh
set -eu
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
python3 -B check.py > check-replay.log
cmp check.log check-replay.log
python3 -B make_figure.py
sh compile.sh
sh compile.sh
python3 -B build_reader.py
```

The outputs are paper.pdf, figure-1.pdf, figure-1.png and index.html.
