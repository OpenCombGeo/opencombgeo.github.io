# Transversal Fans and Intersecting Triangles in Geometric Decompositions

Alexander Tolmachev, 1 January 2027.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

On 3m points in general position, at most m² edge-disjoint triangles can have a proper crossing between edges of every pair. This matches the convex example of Álvarez-Rebollar and coauthors. Also counting shared vertices changes the maximum by a linear term.

## Reading and checking the argument

- Theorem 2 proves Conjecture 3 of Álvarez-Rebollar and coauthors, gives the upper bounds in Conjectures 4.2 and 4.4 of Huemer, Lara and Rubio-Montiel, and disproves their Conjecture 4.5 for all sufficiently large orders. The numbering for the latter paper follows arXiv:1610.01676. Neither chromatic conjecture is settled here.
- The fan lemma prescribes the line in each direction, not just the measure. Check compactness of the zeros before applying the parity argument. The free half-turn on the zero set is essential.
- Opposite sectors have the same index in Figure 1. In the weight bound, the products of expected counts give an upper estimate, not necessarily equality.
- For closed hulls up to six vertices can be near the fan lines. The strict result instead uses a uniform projection margin.
- In the construction all indices start at zero. The two shorter index intervals have sizes at most the modulus. The radial triangles only require shared vertices, not proper crossings with one another.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/transversal-fans-geometric-decompositions.pdf) · [HTML](../../reading/transversal-fans-geometric-decompositions/index.html) · [Notes](../../notes/transversal-fans-geometric-decompositions/index.html)
