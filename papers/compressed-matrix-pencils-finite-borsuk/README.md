# Compressed matrix pencils for the finite Borsuk problem

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The main theorem gives two unconditional exact weighted finite transfer statements for rational block-diagonal matrix pencils with redundant block classes. The high-complex-rank case uses a projected single-pair arithmetic chart and a covariance condition only on the pencil. A separate application compresses the signed regular representation and improves the conditional finite Borsuk exponent deduction for the same parameter under the spread assertion in Korsky's Lemma 3.1. That external assertion is not independently re-proved in this note; the numerical gain comparison is not an unconditional lower bound or optimized numerical record. No finite/unrestricted equality or practical witness count is claimed.

## Reproduction

The proofs are analytic. The schematic figure is not a computational certificate. With Python 3, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic, run from the source directory:

    export SOURCE_DATE_EPOCH=1798588800
    export FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The tested TeX engine is Tectonic 0.17.0, which reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The native MathML reader uses the actual LaTeX auxiliary labels. The included checksums bind the exact manuscript and derived outputs. No human verification or Lean formalization is claimed.

The separate public presentation utility build_integration.py takes the current public tools directory as its argument and prepares reviewed formula spans and reader excerpts. The archive-only author_fixture.py and notes-preview.html are isolated one-article review aids, not public source requirements, proof dependencies or a production release plan. To recreate the full author review archive, run the presentation utilities with the genuine current site fixture and then freeze_package.py.
