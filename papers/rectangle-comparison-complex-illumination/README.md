# A power-law principle for fractional illumination of complex unconditional bodies

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/rectangle-comparison-complex-illumination.pdf) · [Read online](../../reading/rectangle-comparison-complex-illumination/index.html) · [Overview](../../notes/rectangle-comparison-complex-illumination/index.html)

For complex 1-unconditional convex bodies in complex dimension n, the fractional illumination number is at most $2.48004^n$. The ordinary illumination bound has the same exponential base and an additional factor of order $n \log(n+1)$. The uniform rectangle comparison behind these bounds cannot attain base 2.48003, even with arbitrary correlations. This is a limitation of that comparison, not a lower bound for illumination.

## Computational checks

Extract the [verification archive](../../verification/rectangle-comparison-complex-illumination.zip) into an empty directory. The complete source kit includes the same three files inside `verification.zip`. Use Python 3 with mpmath 1.3.0 installed in the active environment. From the extracted directory, run with assertions enabled:

    python3 -B witness.py
    python3 -B barrier.py

Require successful exits. The two lower estimates should exceed 0.000000752 and 0.000000628, respectively. The barrier check should report:

    Tail intervals: 929
    Central intervals: 329
    Central endpoints: 330

The checks use mpmath interval arithmetic. They verify the numerical inequalities, not the analytic reductions in the paper. Neither check uses the illustration.

## Reproduction

Use Python 3 with NumPy, Matplotlib, Pillow and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/rectangle-comparison-complex-illumination.pdf) · [HTML](../../reading/rectangle-comparison-complex-illumination/index.html) · [Notes](../../notes/rectangle-comparison-complex-illumination/index.html)
