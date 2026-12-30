# Limit shapes and quantitative mean projections of totally separable packings

Alexander Tolmachev, 30 December 2026.

The paper proves the qualitative limit shape and leading asymptotic for lower mean projections in totally separable translative packings and in general hereditary closed packing classes. Quantitative finite cube-density transfer gives a logarithmic-loss rate for three-dimensional ellipsoidal difference bodies, including bodies of constant width. The full quantitative Problem 8 and the volume case are not resolved. All proofs are analytical. The dyadic grid figure illustrates the proof, and is not a computational certificate.

## Reproduce the author package

From the extracted archive, use Python 3, Matplotlib, Tectonic with its standard packages available in a normal writable cache, Pandoc, and lxml.

```sh
export MPLCONFIGDIR="$(mktemp -d)"
python -B make_figure.py
XDG_CACHE_HOME=/path/to/writable/tectonic-cache sh compile.sh
python -B build_reader.py
sha256sum -c SHA256SUMS.txt
```

Exact presentation sidecar reproduction also uses the original pinned OpenCombGeo builder: build_integration.py takes its site tools directory; author_fixture.py takes the canonical 680-card local reference. They construct only a private author fixture and do not publish or modify the canonical site. The scientific argument itself is entirely in paper.tex and paper.pdf.

OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, https://opencombgeo.github.io/
