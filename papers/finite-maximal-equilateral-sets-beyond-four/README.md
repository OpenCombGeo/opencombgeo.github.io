# Finite maximal equilateral sets beyond exponent four

Alexander Tolmachev, 31 December 2026

This article establishes finite maximal equilateral sets in real infinite coordinate spaces for every finite exponent above four. It also proves the sharp order of the least cardinality near four. The spherical Walsh construction of Chalmers and Ziegler, and the extension result of Chalmers for exponents between two and four, are credited explicitly.

## Reproduction

The entire proof is analytic. No computer search or external data enter the proof. Figure 1 is an original schematic and is not a numerical certificate.

Compile using Tectonic with a normally populated cache (the optional TECTONIC_BUNDLE environment variable may point to a compatible local bundle):

    sh compile.sh

To regenerate the figure before compilation, install Python 3, NumPy, Matplotlib, and the DejaVu Sans fonts.

    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py

To build the MathML reading edition after compilation, install Pandoc and Python lxml:

    python3 -B build_reader.py

The public site serves the shared reader assets alongside the generated article.

## Online edition

[PDF](../../preprints/finite-maximal-equilateral-sets-beyond-four.pdf) · [HTML](../../reading/finite-maximal-equilateral-sets-beyond-four/index.html) · [Notes](../../notes/finite-maximal-equilateral-sets-beyond-four/index.html)
