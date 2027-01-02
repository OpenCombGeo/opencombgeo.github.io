# Exact orbit shells in the hyperbolic plane and multiplicities of geodesic segments

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/exact-orbit-shells-hyperbolic-plane.pdf) · [Read online](../../reading/exact-orbit-shells-hyperbolic-plane/index.html) · [Overview](../../notes/exact-orbit-shells-hyperbolic-plane/index.html)

Fix a finite set of orientation-preserving isometries of the hyperbolic plane. Among the distinct isometries represented by at most $L$ letters, at most $\exp(o(L))$ send a given point to a given circle. This holds uniformly in the point, center and radius, even without discreteness or algebraicity.

A corresponding bound holds for geodesic segments with prescribed endpoints and length on all covers of a fixed finite-area hyperbolic surface. On one closed surface with algebraic holonomy and two fixed distinct endpoints, the logarithm of the maximum multiplicity up to length $T$ has order $T/\log T$.

The proof does not depend on a computation. To redraw Figure 1, use Python 3.12.16 with ReportLab 4.4.10 and PyMuPDF 1.26.6. No bundle or cache variables are needed for the figure. From this directory run:

    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py

## Reproduction

Use Python 3 with ReportLab, PyMuPDF and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/exact-orbit-shells-hyperbolic-plane.pdf) · [HTML](../../reading/exact-orbit-shells-hyperbolic-plane/index.html) · [Notes](../../notes/exact-orbit-shells-hyperbolic-plane/index.html)
