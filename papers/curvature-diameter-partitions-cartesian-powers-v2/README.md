# Curvature corrections to diameter partitions and ball coverings in Cartesian powers

Alexander Tolmachev · 1 January 2027 · v2 (first published 31 December 2026)

For a compact embedded manifold without boundary, partition its Cartesian powers into parts of bounded Euclidean diameter. Counting parts and minimizing the Shannon entropy of the part label lead to different rates when the squared norm of the second fundamental form varies. For smooth manifolds the leading coefficient of the gap is proportional to the variance of this squared norm.

## Guide to the proof

Theorem 3 compares maximal mass, partition count and ball coverings to first order under the original C³ hypothesis. Sections 2–6 give the proofs and discuss classical rate distortion. Theorems 6 and 8 treat fixed and varying Rényi orders on smooth manifolds. Sections 7–10 prove the second-order estimates and the transitions between orders. Section 11 specializes the second transition to curves of constant curvature.

The proof is analytic and uses no computational certificate. Figure 1 illustrates the four first-order corrections for an ellipse.

## Manuscript and HTML reader

Run the following from the source directory with a populated local Tectonic bundle and cache, Python with lxml, and Pandoc. The reference build used Tectonic 0.17.0 and Pandoc 3.1.11.1.

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux for the MathML reader. To regenerate the illustration before compilation, use `python3 -B make_figure.py` with NumPy 2 or later and Matplotlib. The supplied illustration is sufficient; it is not part of the proof. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/curvature-diameter-partitions-cartesian-powers-v2.pdf) · [Reader](../../reading/curvature-diameter-partitions-cartesian-powers-v2/index.html) · [Notes and history](../../notes/curvature-diameter-partitions-cartesian-powers/index.html) · [First edition](../../preprints/curvature-diameter-partitions-cartesian-powers.pdf) · [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)
