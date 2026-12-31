# A clipping transition in diameter partitions of powers of real projective space

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article evaluates the diameter-partition rate for every dimension at least two and every interior radius in powers of real projective space with the sum angular metric. It identifies the clipping transition for the sum metric. For every finite power metric with exponent at least one, it proves a strict gap between the exponential rates for partitions and half-diameter ball covers and gives its leading asymptotic term at small diameters.

## Reading and checking the argument

Sections 3 and 4 establish the geometric and entropy bounds. Section 5 identifies the transition. Section 6 proves matching partition and ball-cover rates with logarithmic error, and Section 7 evaluates their gap near zero. Section 8 (Theorem 11) treats exponents greater than one by coupling the gains of two rearranged functions. It gives an explicit equivalent for the Riemannian product metric, but does not determine the full partition rate for exponents greater than one. The figure illustrates the scalar profiles, not a numerical certificate.

## Reproduction

The proofs are analytic. With Python, NumPy, Matplotlib, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Set TECTONIC_BUNDLE to an absolute path of the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

Companion: [Diameter partitions of power balls: full and partial covering rates (v2)](../../reading/power-ball-diameter-volume-deficit-v2/index.html).

## Online edition

[PDF](../../preprints/projective-power-diameter-clipping.pdf) · [HTML](../../reading/projective-power-diameter-clipping/index.html) · [Notes](../../notes/projective-power-diameter-clipping/index.html)
