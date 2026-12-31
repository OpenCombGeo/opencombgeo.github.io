# Line transversals to cross-intersecting families of vertical polygons

Alexander Tolmachev, 31 December 2026.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article answers the vertical-polygon question of Holmsen and Tóth as reported by Bárány, Dillon, Pálvölgyi and Varga. It does not settle the unrestricted two-color fractional or bounded-line-cover problem. The effective bound allows incomplete cross-intersection and weighted families; the separate parallel-hyperplane result allows arbitrary convex sets of the opposite color, with codimension-two flats in higher dimensions.

## Reading and checking the argument

- Section 2 specifies finite Ramsey selection numbers and uses random sampling with replacement. The incidence union bound conditions on completeness only after comparing the complete-array and the one-slot-deleted probabilities.
- The second projective frame balances endpoint odds. The two opposite-height chord deviations then force rapidly separated row coordinates. The trial line uses only seven rows and two columns, not the unused test column.
- The diagram depicts the projection and a schematic vertical section; it is not a numerical witness for the theorem.
- Section 3 converts an infeasible subsystem of the classical line-transversal linearization into boundary flats meeting the opposite family. This argument also handles repeated levels.

## Reproduction

The proofs are analytic. No solver or external data is required. With a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The plot uses Matplotlib. The PDF uses the supplied journal style and cached Tectonic bundle. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/vertical-polygons-fractional-piercing.pdf) · [HTML](../../reading/vertical-polygons-fractional-piercing/index.html) · [Notes](../../notes/vertical-polygons-fractional-piercing/index.html)
