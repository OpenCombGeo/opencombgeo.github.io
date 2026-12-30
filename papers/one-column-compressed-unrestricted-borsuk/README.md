# A one-column compressed construction for the unrestricted Borsuk number

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The general one-column Gaussian covariance lemma is unconditional. The compact Borsuk lower-bound application uses Korsky's all-real-image singular-value-spread assertion, Lemma 3.1 of Hexagon 2612.05775v1, as an explicit external hypothesis. No independent proof of that assertion, finite witness, finite/unrestricted equality, optimized numerical record, or unconditional asymptotic lower-bound claim is made. The exponent comparison is only for the same fixed qualifying parameter.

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
