# Smallest translation covers for a family of nonregular hexagonal norms

Alexander Tolmachev, 1 January 2027, v2. [First edition](../../preprints/translation-covers-nonregular-hexagonal-norms.pdf).

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/translation-covers-nonregular-hexagonal-norms-v2.pdf) · [Read online](../../reading/translation-covers-nonregular-hexagonal-norms-v2/index.html) · [Overview](../../notes/translation-covers-nonregular-hexagonal-norms/index.html)

The dual unit ball is given by |u| ≤ a, |v| ≤ b and |u + v| ≤ b, where 0 < a < 1/3 and a + 2b = 1. Among planar convex bodies containing a translate of every closed curve of unit length in this norm, the minimum area is half the reciprocal of the area of the dual unit ball. The four minimizers up to translation are a kite, a triangle and their negatives.

## Reproduction

Run the commands below from the article directory. Use Python 3.10 or later, Pillow, lxml, NumPy, Matplotlib, Pandoc and Tectonic. The build runs offline. Set TECTONIC_BUNDLE to an absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. To recreate the figure and article, run:

    export MPLCONFIGDIR="$PWD/mpl-cache" SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The first edition covered the range up to and including 3/11. This revision extends the classification to the entire branch below 1/3. Reproduction of bytes depends on matching tools, fonts, bundle and cache. No computational verification archive is needed.
