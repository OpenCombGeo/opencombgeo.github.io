# Sublinear quantitative Helly numbers for discrete planar sets

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

This note answers the planar case of Question 1 in Section 1.5 of Averkov et al. (2017), uniformly over sets with bounded ordinary Helly number. Its main finite geometric theorem concerns the existence of arbitrarily large closed-empty polygons in planar point sets containing a positive fraction of points in convex position. Section 2 contains the compactness and greedy proof; Section 3 transfers it to quantitative Helly numbers. Appendix A gives a computable threshold by decidability of real closed fields. No higher-dimensional solution or effective power-saving rate is claimed.

The proof is analytic. Figure 1 is an original explanatory schematic, not a certificate. No empirical data are needed.

## Reproduction

Run with Python, NumPy, Matplotlib, and populated Tectonic bundle and cache:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Use the absolute path to the populated bundle for TECTONIC_BUNDLE, and a populated local cache for XDG_CACHE_HOME. Pandoc and lxml are required for native MathML. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/sublinear-quantitative-helly-planar.pdf) · [HTML](../../reading/sublinear-quantitative-helly-planar/index.html) · [Notes](../../notes/sublinear-quantitative-helly-planar/index.html)
