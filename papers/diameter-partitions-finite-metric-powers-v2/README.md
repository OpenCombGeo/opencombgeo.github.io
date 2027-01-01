# Diameter Partitions and Half-Diameter Balls in Powers of Finite Metric Spaces

Alexander Tolmachev · 1 January 2027 · v2

For a finite metric space on at least three letters with minimum distance one, the sharp universal radius for equality of partition and ball-cover rates depends on the objective. For a uniform random word it is the reciprocal of the alphabet size for all Rényi orders from one to infinity. For a nonuniform source, the least letter probability gives an explicit interval of equality for Shannon entropy.

## Guide to the proof

The weighted two-family inequality is in Section 3. Sections 4–6 control the optimizing scale for part counts. Section 7 treats types and rate distortion. Sections 8–10 address extremal size, examples and sharpness. Section 11 develops the composition and entropy thresholds by comparing the input and output of a minimizing channel.

The proof is analytic. The illustration concerns the original counting problem.

## Manuscript and HTML reader

Run the following from the source directory with a populated local Tectonic bundle and cache, Python with lxml, and Pandoc. The reference build used Tectonic 0.17.0 and Pandoc 3.1.11.1.

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux for the MathML reader. To regenerate the illustration before compilation, use `python3 -B make_figure.py` with NumPy 2 or later and Matplotlib. The supplied illustration is sufficient; it is not part of the proof. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/diameter-partitions-finite-metric-powers-v2.pdf) · [Reader](../../reading/diameter-partitions-finite-metric-powers-v2/index.html) · [Notes and history](../../notes/diameter-partitions-finite-metric-powers/index.html) · [First edition](../../preprints/diameter-partitions-finite-metric-powers.pdf) · [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)
