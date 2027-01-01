# Sharp Asymptotics for Cross-Intersecting Families in the Biased Cube and Products of Slices

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

A tuple of families is cross-intersecting at threshold t if every selection of one set from each family has at least t elements in common. For any fixed number of families, we determine sharp relative asymptotics in two settings.

- In the biased cube all families use the same bias. The optimum is taken over all finite ground lengths. The result is uniform below the critical bias as the intersection threshold grows. For two families this gives an asymptotic form of the conjecture of Lee, Siggers and Tokushige.
- On a fixed number of blocks, each family can have its own rank, repeated in every block. The comparison includes the leading constant in the dense interior. For two families the constraint bounds the Hamming distance between words from opposite families. It does not settle a finite classification; in fact the unrestricted exact Hirschorn formula is false.

## Method and figure

Shifting gives a witnessing prefix for each tuple of sets. The proof localizes the witnesses, then sums over possible changes of prefix using an inequality on a smaller cube. Near the critical bias, Gaussian separation replaces localization.

The drawing shows two walks of length 34 with 15 upsteps each. Their heights at prefix length 14 sum to 14, witnessing threshold 7. The horizontal bars indicate the intervals from the first to the last time within three units of each maximum. The example illustrates the definitions, not an extremal pair.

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

[PDF](../../preprints/cross-intersection-cubes-slices.pdf) · [HTML](../../reading/cross-intersection-cubes-slices/index.html) · [Notes](../../notes/cross-intersection-cubes-slices/index.html)
