# A strict volume deficit for diameter partitions of power balls

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article establishes a quantitative improvement over the volume exponent for covers by arbitrary bounded-diameter sets, including partial covers. It imports the scalar generalized Gaussian classification from Eriksson (2026), with earlier work by Dytso et al., Kravatskiy and Chen et al. credited. It does not claim exact diameter rates at nonexceptional powers.

## Checking the argument

- Section 2 derives the reflected two-marginal entropy deficit and Wasserstein estimate.
- Section 3 iterates the coupling conditional on both histories; the pointwise diameter bounds the joint cost, and the marginal entropy chain rules telescope.
- Section 4 applies the prior scalar classification and derives strict lower bounds. The illustration is schematic; all estimates are analytic.

## Reproduction

With Python, NumPy, Matplotlib, Pandoc, lxml, and a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Use the absolute path to the populated bundle for TECTONIC_BUNDLE, and a populated local cache for XDG_CACHE_HOME. Byte identity depends on matching tools, fonts and cache. No solver or external data is required.

## Online edition

[PDF](../../preprints/power-ball-diameter-volume-deficit.pdf) · [HTML](../../reading/power-ball-diameter-volume-deficit/index.html) · [Notes](../../notes/power-ball-diameter-volume-deficit/index.html)
