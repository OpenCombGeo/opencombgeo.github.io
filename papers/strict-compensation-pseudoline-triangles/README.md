# Strict compensation for shared triangular sides in affine pseudoline arrangements

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/strict-compensation-pseudoline-triangles.pdf) · [Read online](../../reading/strict-compensation-pseudoline-triangles/index.html) · [Overview](../../notes/strict-compensation-pseudoline-triangles/index.html)

Consider at least four affine pseudolines, every pair crossing exactly once. A crossing of multiplicity $m$ costs $m(m-2)$ bounded edges relative to a simple arrangement. A side shared by two triangular faces recovers one incidence. Join multiple crossings on a common pseudoline and let $c$ count the resulting components. If $D$ counts shared sides, the paper proves

$$
\sum_{v:\,m_v\ge 3} m_v(m_v-2)-D\ge c.
$$

For double and triple crossings, Howe, Huffman, Kohlmeyer and Kruer proved the non-strict bound asked about by Parpalak and Utkin. The component estimate proves strictness whenever there is a multiple crossing and allows arbitrary multiplicities. A separate estimate for even orders retains a correction for one-sided ports. The exact maximum in the Kobon triangle problem is not determined.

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

[PDF](../../preprints/strict-compensation-pseudoline-triangles.pdf) · [HTML](../../reading/strict-compensation-pseudoline-triangles/index.html) · [Notes](../../notes/strict-compensation-pseudoline-triangles/index.html)
