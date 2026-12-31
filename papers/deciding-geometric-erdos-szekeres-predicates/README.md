# Deciding the Erdős–Szekeres property for semialgebraic predicates in arbitrary dimension

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The algorithm decides Question 2 of Bukh and Matoušek for finite families of semialgebraic predicates. It tests unbounded finite lengths, not the existence of an infinite real witness.

## Reading and checking the argument

- Section 1 reduces the problem to simultaneous satisfaction of negated predicates. Figure 1 illustrates the finite example on page 6 of the cited preprint by Bukh and Matoušek. The script checks every pair and the failure to extend the sequence.
- Sections 2 and 3 explain the use of scales and the finite decision test for repeated linear constraints.
- Section 4 separates terms in multilinear forms on lifted points.
- Sections 5 and 6 encode a common transformation and state the finite test.
- Section 7 proves both implications. The ordered extension is used for necessity only.
- Section 8 treats fixed parameters and explains the limits of the algorithm.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/deciding-geometric-erdos-szekeres-predicates.pdf) · [HTML](../../reading/deciding-geometric-erdos-szekeres-predicates/index.html) · [Notes](../../notes/deciding-geometric-erdos-szekeres-predicates/index.html)
