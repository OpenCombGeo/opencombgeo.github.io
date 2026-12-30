# Finite transfer for matrix-pencil orthogonality and Borsuk's problem

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The main theorem proves an exact weighted finite transfer for simultaneous bilinear orthogonality constraints from a rational matrix subspace. The real matrix domain has full row rank, and the proof uses two weak limits, multifrequency Fourier estimates, a skew-centered profinite matrix group and exact local incidence. As a separate application, the finite super-square-root Borsuk lower bound follows under the singular-spread assertion of Lemma 3.1 in the cited version of Korsky's preprint. The prior lemma is used as an external input, not independently re-proved in the note. The transfer and the intermediate finite lower-bound theorem do not require that particular pencil. No unrestricted finite/compact Borsuk equality or practical witness-size estimate is claimed.

## Reproduction

The mathematics is analytic. The included figure is a schematic of the proof rather than a computational certificate. With Python 3, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, run from the source directory:

```sh
export SOURCE_DATE_EPOCH=1798588800
export FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
export MPLCONFIGDIR="$PWD/mpl-cache"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The tested TeX engine is Tectonic 0.17.0, which reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses the actual LaTeX auxiliary labels. The checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

The separate `build_integration.py` prepares reviewed formula spans and reader excerpts with the current public presentation tools. `author_fixture.py` produces an isolated one-article Notes preview using the checked canonical site fixture; that is a review aid rather than a production release plan. To recreate the full author review archive, run both these utilities with the genuine current site fixture and then `freeze_package.py`.
