# A power saving in exact-distance coloring of hyperbolic surfaces

Alexander Tolmachev, 1 January 2027 · v2 (first published [20 December 2026](../../preprints/hyperbolic-genus-power-finite-area.pdf))

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/hyperbolic-genus-power-finite-area-v2.pdf) · [Read online](../../reading/hyperbolic-genus-power-finite-area-v2/index.html) · [Overview and history](../../notes/hyperbolic-genus-power-finite-area/index.html)

On a complete connected orientable hyperbolic surface without boundary and of finite area $2\pi T$, each prescribed intrinsic distance $d>0$ can be avoided with $O(T^{2/3})$ colors. For $d\ge10$ the same bound holds for the entire interval $[d,d+1/2]$. Both bounds had exponent $3/4$ in the first edition.

For closed surfaces of genus $g$, the worst case over metrics and starting distances $d\ge10$ for $[d,d+w]$ requires $g^{2/3+o(1)}$ colors, uniformly for $0<w\le1/2$. The lower bound allows the distance to vary with the width. It does not cover a singleton. For one exact distance and $m$ points the paper gives the additional upper bound $O(T^{1/2}m^{1/8})$.

## Reproduction

Run in this edition’s source directory in a local checkout. Use Python 3.12 with lxml 6.1.1, ReportLab 4.4.10 and PyMuPDF 1.26.6, Pandoc 3.1.11.1 and Tectonic 0.17.0. Supply an absolute local Tectonic bundle path and its populated cache root. The first command below checks those settings. Figure generation is optional if both supplied figures are present.

    : "${TECTONIC_BUNDLE:?Set an absolute local path}" "${XDG_CACHE_HOME:?Set an absolute local path}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py
    cmp paper.pdf ../../preprints/hyperbolic-genus-power-finite-area-v2.pdf
    cmp index.html ../../reading/hyperbolic-genus-power-finite-area-v2/index.html

Compilation uses only cached inputs. Keep paper.aux for the reader. These commands create the PDF and HTML here, not in the published directories. Open the linked reader above for the correct relative asset and navigation paths. Exact byte comparisons require matching tools, fonts, bundle and cache.
