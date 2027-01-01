# The sharp radius ratio for piercing pairwise intersecting disks by three points

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/sharp-radius-ratio-three-point-piercing.pdf) · [Read online](../../reading/sharp-radius-ratio-three-point-piercing/index.html) · [Overview](../../notes/sharp-radius-ratio-three-point-piercing/index.html)

Three points suffice to pierce every finite family of pairwise intersecting closed planar disks with positive radii when the ratio of the largest radius to the smallest is at most 3 + 2√3. This sharp bound extends the ratio of three proved by Keil and Mondal and matches the obstruction implicit in Danzer’s ten-disk construction. The new sharpness example uses just two sizes: one small disk and fourteen congruent large disks.

## Reproduction

Use Python 3 with NumPy, Matplotlib, Pillow and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/sharp-radius-ratio-three-point-piercing.pdf) · [HTML](../../reading/sharp-radius-ratio-three-point-piercing/index.html) · [Notes](../../notes/sharp-radius-ratio-three-point-piercing/index.html)
