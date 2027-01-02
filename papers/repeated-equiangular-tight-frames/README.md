# Repeated equiangular tight frames and a sharp uniform exponent

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/repeated-equiangular-tight-frames.pdf) · [Read online](../../reading/repeated-equiangular-tight-frames/index.html) · [Overview](../../notes/repeated-equiangular-tight-frames/index.html)

Suppose an equiangular tight frame of $L$ lines with coherence $\alpha$ exists in real or complex dimension $d$. For a list of $n=qL+r$ unit vectors, with $q\ge 1$ and $0\le r<L$, consider the ordered-pair energy

$$
\sum_{i\ne j}\bigl|\,|\langle x_i,x_j\rangle|^2-\alpha^2\,\bigr|^p.
$$

For $0<p\le q/(q+1)$ the minimizers are precisely balanced repetitions of the lines of such a frame: each line occurs $q$ or $q+1$ times. The exponent is sharp uniformly at fixed quotient over the complex numbers and for odd quotients over the reals. For even real quotients the optimal uniform exponent lies in $[q/(q+1),(q+1)/(q+2)]$. Across all quotients the optimal uniform exponent is $1/2$ over either field.

Sections 5–7 prove a strict improvement for real simplex lines only: $L=d+1$ and $2L\le n<3L$, so $q=2$. For some absolute $\varepsilon>0$, balanced repetitions are still the only minimizers for $0<p\le 2/3+\varepsilon$. The proof extracts clusters from near equality, passes to a limit of three-by-three sign blocks and rules out the resulting sign patterns. It gives no explicit $\varepsilon$. The uniform threshold for the minimum formula in this family lies in $(2/3,3/4]$. Whether the strict improvement extends to arbitrary real frame sizes is open.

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

[PDF](../../preprints/repeated-equiangular-tight-frames.pdf) · [HTML](../../reading/repeated-equiangular-tight-frames/index.html) · [Notes](../../notes/repeated-equiangular-tight-frames/index.html)
