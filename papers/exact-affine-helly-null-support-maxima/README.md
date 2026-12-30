# Successive width constraints and exact volumetric Helly obstructions

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This analytic note gives an infinite exact volumetric Helly obstruction for affine copies (in minimum-volume enclosing ellipsoid position) and for scaled isometric copies (in minimum enclosing ball position). Successive strict local width minima on orthogonal complements fix nearby orientations, leaving a lower-dimensional group of rotations. A locally spherical-measure-zero maximum level of support on the remaining sphere suffices. It includes the ambient case and constructs examples with arbitrarily many successive global-minimum width directions before reaching such a level. Prior enclosing-ball reductions, fixed truncated-ball directional width and short-interval constructions, moving-maximum interval constructions and planar isometric classification are explicitly credited. No classification of all affine witness bodies or all higher-dimensional isometric witness bodies is claimed. The figures are illustrative, not a numerical proof certificate.

## Reproduction
From the extracted source directory, with Python 3, Matplotlib, NumPy, lxml, Pandoc (native MathML) and Tectonic:
```sh
export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
export MPLCONFIGDIR="$PWD/mpl-cache"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```
Tectonic 0.17.0 may need its standard public TeX bundle on the first run. The native MathML reader uses actual auxiliary labels. Included checksum manifest binds the manuscript and generated outputs. No human verification or Lean formalization is claimed.

The separate presentation utility build_integration.py takes the current public tools directory and produces reviewed formula spans and excerpts. The archive-only author_fixture.py and notes-preview.html are isolated one-article review aids, not proof dependencies or a release plan. To recreate the full author review archive, run the presentation utilities with the genuine current site fixture and then freeze_package.py.
