# Forest decompositions and rigidity in power norms

Alexander Tolmachev · 1 January 2027 · v3  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/forest-decompositions-lp-rigidity-v3.pdf) · [Reader](../../reading/forest-decompositions-lp-rigidity-v3/index.html) · [Notes and history](../../notes/forest-decompositions-lp-rigidity/index.html#history) · [BibTeX](citation.bib)

For a finite simple graph, the existence of an independent placement in a three-dimensional power norm is equivalent to decomposition into three forests, for every finite exponent above one except two. The [first edition](../../preprints/forest-decompositions-lp-rigidity.pdf) left the fourth power open. The [second edition](../../preprints/forest-decompositions-lp-rigidity-v2.pdf) supplied that case. The third edition improves the exponent thresholds in higher dimensions (Theorem 2) and gives an asymptotically sharp sufficient dimension in terms of maximum degree for every odd integer exponent above one (Theorem 3). Corollary 5 distinguishes infinitesimal rigidity at some placement from local rigidity at almost every placement.

## Exact checks

Extract the [verification archive](../../verification/forest-decompositions-lp-rigidity-v3.zip) in a fresh directory. Run the following with Python 3.8 or later and the standard library:

    sha256sum -c SHA256SUMS.txt
    python3 -B verify.py > actual.txt
    cmp actual.txt expected.txt

Section 8 uses the exponent r equal to the norm exponent minus one. For r = 3 the last row of the matrix encodes the extra equation; for r = 5, 7 and 9 all rows are evaluations. The program checks primality and computes the following determinant residues:

    r   matrix      det mod 10007
    3   augmented 39
    5   ordinary  5565
    7   ordinary  9854
    9   ordinary  3144

The computation verifies the four finite determinants. The incidence argument giving the extra equation is in Section 9.

## Rebuild the article

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc 3.1.11.1, and Tectonic 0.17.0. Export TECTONIC_BUNDLE and XDG_CACHE_HOME as absolute paths to a populated local bundle and its cache root. In this source directory run:

    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The supplied figure files also allow rebuilding without running the figure script. Compilation is offline. Keep paper.aux for the reader, which checks the MathML annotations, cross-references and elimination pseudocode against the source. Exact byte reproduction depends on the toolchain, font files, bundle and cache.
