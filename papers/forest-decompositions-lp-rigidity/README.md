# Forest decompositions and rigidity in power norms

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The sparsity characterization holds at all nonintegral exponents above one and at all sufficiently large integers in each fixed dimension. In dimension three only the non-Euclidean exponent four is left undecided here.

## Exact checks

Download the [verification ZIP](../../verification/forest-decompositions-lp-rigidity.zip) and extract it in a fresh directory. Run `python3 -B verify.py` with Python 3.8 or later. No third-party modules are needed for this check. The three lines are:

    3 5 5 5565
    3 5 7 9854
    3 5 9 3144

These are the dimensions, numbers of neighbors, local exponents and determinant residues modulo 10007. They certify the interpolation step for exponents six, eight and ten in dimension three.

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

[PDF](../../preprints/forest-decompositions-lp-rigidity.pdf) · [HTML](../../reading/forest-decompositions-lp-rigidity/index.html) · [Notes](../../notes/forest-decompositions-lp-rigidity/index.html)
