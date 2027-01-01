# Cartesian powers and the covering index

Alexander Tolmachev, 1 January 2027 · v2 (first published [21 December 2026](../../preprints/cartesian-covering-index.pdf))

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/cartesian-covering-index-v2.pdf) · [Read online](../../reading/cartesian-covering-index-v2/index.html) · [Overview](../../notes/cartesian-covering-index/index.html)

The qualitative gap for Cartesian powers now has a lower bound in terms of the Banach–Mazur distance to a cube. A rounding theorem for weak tilings gives a common power bound for fractional covering and illumination over compact intervals of scales above one.

## Reproduction

Run the commands below from the article directory. Use Python 3.10 or later, Pillow, lxml, NumPy, Matplotlib, Pandoc and Tectonic. The build runs offline. Set TECTONIC_BUNDLE to an absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. To recreate the figure and article, run:

    export MPLCONFIGDIR="$PWD/mpl-cache" SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Byte reproduction depends on matching tools, fonts, bundle and cache. No computational verification archive is needed.
