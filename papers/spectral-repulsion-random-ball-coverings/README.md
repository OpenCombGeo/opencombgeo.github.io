# Spectral repulsion and random ball coverings in high dimensions

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The complete-coverage threshold for balls centered at a translation-invariant determinantal point process on a packing torus agrees with the Poisson threshold up to an additive error of order the dimension, uniformly over all admissible Fourier spectra. In particular, spectral repulsion cannot improve the leading or second-order terms of the random-model density for tori of bounded exponential volume ratio. This does not resolve any unrestricted deterministic covering bound.

## Reproduction

The mathematics is entirely analytic. The included lens figure is explanatory rather than a computational certificate. With Python 3, NumPy, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, run from the source directory:

    export SOURCE_DATE_EPOCH=1798588800
    export FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The tested TeX engine is Tectonic 0.17.0, which reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses the actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

The separate build_integration.py prepares reviewed formula spans and reader excerpts with the current public presentation tools. The author_fixture.py reproduces an isolated Notes preview for this manuscript using the checked canonical site fixture; this is not a production release plan. The Notes preview is a review aid rather than a deployed Notes payload.
