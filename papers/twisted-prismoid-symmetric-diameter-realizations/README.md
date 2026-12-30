# Explicit symmetric diameter realizations and independence numbers of twisted prismoids

Alexander Tolmachev, 30 December 2026.

The paper proves a direct explicit symmetric diameter realization for every twisted prismoid with odd circumference and even width, and calculates the independence numbers of the entire two-parameter family including and excluding the apex. The old global leading independence asymptotic is credited to the preceding combinatorial and geometric results. The general symmetry conjecture remains open.

The proofs are analytical, including the unique real algebraic radius roots. The figure is illustrative numerical evaluation of the construction and not a certificate.

## Reproduction

Use Python 3, Matplotlib, Tectonic with its standard packages available in a normal writable cache, lxml and Pandoc.

```sh
export MPLCONFIGDIR="$(mktemp -d)"
python -B make_figure.py
XDG_CACHE_HOME=/path/to/writable/tectonic-cache sh compile.sh
python -B build_reader.py
sha256sum -c SHA256SUMS.txt
```

The exact presentation sidecar build also uses the original pinned OpenCombGeo builder: build_integration.py takes its site tools directory and author_fixture.py takes the canonical 680-card local reference. Neither script publishes or changes the reference.

OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, https://opencombgeo.github.io/
