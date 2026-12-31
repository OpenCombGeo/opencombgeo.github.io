# Factor-Critical Augmentation and Flips of Plane Matchings

Alexander Tolmachev, 31 December 2026.
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Every plane union of odd matchings of a common odd-sized finite point set in general position has a factor-critical plane completion. This implies that two compatible odd plane matchings can be reconfigured by a linear number of flips. The logarithmic compatibility-chain theorem for perfect matchings then gives an O(n log n) upper bound for the diameter of the odd plane matching flip graph on a general-position n-point set.

## Reading and checking the argument

- The augmentation theorem protects every prescribed matching edge, not every edge of an arbitrary plane graph containing an odd matching. The single-matching completion is implicit in the earlier proof of moving the unmatched vertex.
- Check the Gallai–Edmonds decomposition and the rooted tree of components. The protected graph must preserve all formerly exposable vertices.
- In the cut count, keep the two sides of each edge and the distinct corner copies separate. The shortest-path argument uses the intrinsic metric of the cut-open, triangulated complex and is valid at slit tips and flat junctions.
- The equality case pairs the two different component colors on either side of each cut; the distinct unordered component pairs of the rooted tree make this impossible. Figure 1 illustrates this step.
- The algorithm searches visible pairs directly. It does not need to choose numerical cut coordinates. The proof uses the published abstract-graph flip theorem and compatibility-chain theorem, with exact citations in the text.
- The result improves the general upper bound, but does not determine the sharp order; a logarithmic gap remains.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/factor-critical-augmentation-plane-matchings.pdf) · [HTML](../../reading/factor-critical-augmentation-plane-matchings/index.html) · [Notes](../../notes/factor-critical-augmentation-plane-matchings/index.html)
