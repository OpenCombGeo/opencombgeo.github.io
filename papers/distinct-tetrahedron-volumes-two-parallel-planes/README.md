# Distinct tetrahedron volumes in two parallel planes

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For all sufficiently large n, the exact minimum number of distinct positive tetrahedron volumes determined by n points spanning three-space and lying in the union of two distinct parallel planes is floor((n−1)/3). The proof combines shared directions, long arithmetic projections, a determinant-polar area estimate, a lattice basis reduction, and a maximal primitive direction sieve. The unrestricted Erdős–Purdy–Straus conjecture remains open.

## Reproduction

The mathematics is entirely analytic. The included figure illustrates the classical upper construction and is not a computational certificate. With Python 3, NumPy, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, run from the source directory:

```sh
export SOURCE_DATE_EPOCH=1798588800
export FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
export MPLCONFIGDIR="$PWD/mpl"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The tested TeX engine is Tectonic 0.17.0, which reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses the actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

The separate `build_integration.py` prepares reviewed formula spans and reader excerpts with the current public presentation tools. `author_fixture.py` produces an isolated one-article Notes preview using the checked canonical site fixture; it is not a production release plan. The reviewed Notes preview is a review aid rather than a deployed Notes payload.
