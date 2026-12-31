# The remainder term for double-normal pairs in Euclidean space

Alexander Tolmachev, 31 December 2026

This article settles the eventual exact count for both variants of double-normal pairs in three dimensions, posed by Martini and Soltan (2005), and determines the extremal graph types. The remainder over the balanced multipartite graph count is eventually constant in dimensions of the form two to the power r plus r, and of linear order in every other dimension d ≥ 3. No effective threshold or exact higher-dimensional constants are claimed. The leading coefficient and cube lift are credited to Talia (2026) and earlier work of Pach, Swanepoel, and Kupavskii.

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

[PDF](../../preprints/double-normal-pairs-remainder.pdf) · [HTML](../../reading/double-normal-pairs-remainder/index.html) · [Notes](../../notes/double-normal-pairs-remainder/index.html)
