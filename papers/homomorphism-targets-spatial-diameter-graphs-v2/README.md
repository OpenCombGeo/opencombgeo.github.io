# Homomorphism targets for spatial diameter graphs of large odd girth

Alexander Tolmachev, 1 January 2027, v2. [First edition](../../preprints/homomorphism-targets-spatial-diameter-graphs.pdf).

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/homomorphism-targets-spatial-diameter-graphs-v2.pdf) · [Read online](../../reading/homomorphism-targets-spatial-diameter-graphs-v2/index.html) · [Overview](../../notes/homomorphism-targets-spatial-diameter-graphs/index.html)

The targets are exactly the graphs that receive a homomorphism from a layered cone over an odd cycle. Recognizing them is undecidable. For odd girth at least g, the largest k-fold Borsuk number is 2k + 2 when g ≥ 9k/2 + 1 and 2k + 4 when k = g − 2 for odd g ≥ 9.

## Reproduction

Run the commands below from the article directory. Use Python 3.10 or later, Pillow, lxml, NumPy, Matplotlib, Pandoc and Tectonic. The build runs offline. Set TECTONIC_BUNDLE to an absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. To recreate the figure and article, run:

    export MPLCONFIGDIR="$PWD/mpl-cache" SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

This revision sharpens the odd-girth bounds for maps to a prescribed cone, with a stronger bound for parity embeddings in the projective plane. It adds two exact ranges for multiple Borsuk numbers and a dual circuit-packing criterion for all multiplicities. Reproduction of bytes depends on matching tools, fonts, bundle and cache. No computational verification archive is needed.
