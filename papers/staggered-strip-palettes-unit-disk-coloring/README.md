# Staggered strip palettes for coloring unit disk graphs

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The theorem bounds the ordinary chromatic number of every finite unit disk intersection graph in terms of its clique number w by A*w + 3*sqrt((13*w/2)*log(10000*e*w^2)) + 100, with A=47803363/16777216. It gives a uniform multiplicative bound (3-1/50000)*w. The improvement over the earlier implicit bound is quantitative and methodological; a factor below three already follows from the prior fractional strip bound and the intermediate residual-coloring estimate of da Fonseca and Dutta. No exact optimum, algorithmic running time or approximation guarantee relative to the chromatic number is asserted.

## Reproduction

All mathematical arguments are analytic. The figure illustrates the vacancy rule and is not a computational certificate. With Python 3, Matplotlib, lxml, Pandoc (native MathML) and Tectonic, run from the source directory:

```sh
export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME=/path/to/your/ordinary/writable/tectonic/cache
export MPLCONFIGDIR="$PWD/mpl-cache"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The tested TeX engine is Tectonic 0.17.0; it reruns LaTeX until auxiliary files stabilize. Populate the cache through an ordinary authorized Tectonic installation if the local public bundle is unavailable. The HTML reader uses actual auxiliary labels and Pandoc native MathML. The checksums bind the source and derived artifacts. No human verification or Lean formalization is claimed.

The separate `build_integration.py` prepares reviewed formula spans and reader excerpts with the current public presentation tools. `author_fixture.py` produces an isolated one-article Notes preview using the checked canonical site fixture; this is a review aid rather than a production release plan. To recreate the full author review archive run both utilities with the genuine current site fixture and then `freeze_package.py`.
