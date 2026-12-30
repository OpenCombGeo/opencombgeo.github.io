# The Sharp Almost-Regularity Threshold for Diameter-Ramsey Simplices

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This paper gives the exact answer to Problem 3.2 of Corsten and Frankl (2018): for nondegenerate d-dimensional simplices with d at least two, the threshold of the average normalized squared-distance deficit is 2/(d(d+1)). The old inclusive lower bound is due to Frankl, Pach, Reiher and Rödl. Sharpness follows by preserving the deficit of a strictly forbidden triangle under a unit-distance orthogonal extension. Neither the general diameter-Ramsey classification nor the 135-degree endpoint is addressed.

## Reproduction

The entire proof is analytic. The figure illustrates the triangle family, not a computational certificate. With Python 3, Matplotlib, NumPy, lxml, Pandoc (native MathML) and a functioning standard Tectonic installation, run from the source directory:

```sh
export SOURCE_DATE_EPOCH=1798588800
export FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME="$PWD/.cache"
export MPLCONFIGDIR="$PWD/mpl"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The tested TeX engine is Tectonic 0.17.0, which automatically reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses the actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

`build_integration.py` takes the verified current public presentation `tools` directory and prepares the literal card formula and reviewed reader excerpt sidecars. `author_fixture.py` builds a separate author-only Notes preview, not a production release plan; `notes-preview.html` is a review aid rather than a deployed Notes payload.
