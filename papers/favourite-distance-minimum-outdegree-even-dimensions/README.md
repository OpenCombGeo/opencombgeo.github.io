# The Maximum Minimum Out-Degree in Favourite-Distance Digraphs in Even Dimensions

Alexander Tolmachev, December 29, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The theorem determines the exact eventual maximum minimum out-degree in every fixed even dimension at least six, describes all configurations at the optimal scale up to at most two exceptional points, and gives the exact unit-distance minimum-degree corollary. It applies the earlier total-arc stability theorem of K. J. Swanepoel to the minimum degree, a different extremal objective. The distinct historical three-dimensional question, dimension four, odd dimensions, and finite small-n thresholds are not addressed.

## Reproduction

All mathematics is analytic. The figure illustrates the circle quarter-turn configurations; no computation or search is used as a proof certificate. The exact collection presentation style is included.

With Python 3, Matplotlib, NumPy, lxml, Pandoc (native MathML) and a functioning standard Tectonic installation, run from the source directory:

```sh
export SOURCE_DATE_EPOCH=1798502400
export FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME="$PWD/.cache"
export MPLCONFIGDIR="$PWD/mpl"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The tested TeX engine is Tectonic 0.17.0, which automatically reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader is built using the actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

`build_integration.py` takes the verified current public presentation `tools` directory and prepares the literal card formula and reviewed reader excerpt sidecars. `author_fixture.py` builds a separate author-only Notes preview, not a production release plan. `notes-preview.html` is a review aid rather than a deployed Notes payload.
