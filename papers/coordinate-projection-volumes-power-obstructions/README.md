# Closedness and Power Obstructions for Coordinate Projection Volumes

Alexander Tolmachev, 31 December 2026  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[Paper](https://opencombgeo.github.io/preprints/coordinate-projection-volumes-power-obstructions.pdf) · [Reader](https://opencombgeo.github.io/reading/coordinate-projection-volumes-power-obstructions/) · [BibTeX](citation.bib)

For a compact set of positive volume, record the logarithm of its projection volume on each nonempty coordinate subset. The region of these lists is closed. Among multipliers greater than one, precisely the integers preserve the region in all dimensions. The two questions are Conjectures 13 and 14 of [Leader, Ranđelović and Räty](https://arxiv.org/abs/1909.12858).

## Checking the argument

- Section 2 replaces each coordinate by at most $2^{n-1}$ values without changing the normalized volumes. The converse construction allows boxes with zero-length sides. The region of positive ordinary volumes, not necessarily its logarithmic image, is semialgebraic.
- Section 3 gives an inclusion–exclusion inequality. In dimension six, setting $t=1/10$ and taking the power $3/2$ would require $(2.8)^{3/2}\ge 3(1.9)^{3/2}-3$. The figure script checks the two strict numerical bounds by rational arithmetic. The illustration uses $t=1/2$ for clarity. A finite difference gives the general counterexamples; thickening preserves the strict violation.
- Section 4 reduces the dimension to five for powers strictly between one and two. It encodes the restrictions by overlapping sets of auxiliary coordinates and uses independent conditional samples in the proof.
- Section 5 combines independent copies to handle integer powers. A zero count for exponential sums yields a uniform threshold for real powers in each fixed dimension. Section 6 discusses the open problem of finding the optimal threshold.

## Reproduction

The proofs are analytic. Use Python with NumPy, Matplotlib, lxml and Pillow, plus Pandoc and Tectonic with a populated local bundle. Set TECTONIC_BUNDLE to the absolute bundle path and XDG_CACHE_HOME to a writable cache if necessary.

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux from compilation for the reader.

## Online edition

[PDF](../../preprints/coordinate-projection-volumes-power-obstructions.pdf) · [HTML](../../reading/coordinate-projection-volumes-power-obstructions/index.html) · [Notes](../../notes/coordinate-projection-volumes-power-obstructions/index.html)
