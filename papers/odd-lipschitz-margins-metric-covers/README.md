# Odd Lipschitz margins and the cost of metric covers

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/odd-lipschitz-margins-metric-covers.pdf) · [Read online](../../reading/odd-lipschitz-margins-metric-covers/index.html) · [Overview](../../notes/odd-lipschitz-margins-metric-covers/index.html)

Suppose an isometric involution moves each point by at least $2T$. At finitely many points prescribe positive lower bounds on the maximum norm of an odd $1$-Lipschitz map into real $p$-space. If these margins cannot all be met, the sum of their $p$th powers is at least $T^p/p!$. A single sample orbit gives a local version of this bound at every radius up to $T$.

The proof compares each coordinate with two moving distance cones. Applications include a bound for the weight of a lightest odd cycle in a graph of chromatic number at least $p+2$ and a lower bound for Hausdorff measure at every scale about one point of a compact quotient under a Borsuk–Ulam hypothesis. The exponent is sharp; the constants are not claimed to be optimal.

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

[PDF](../../preprints/odd-lipschitz-margins-metric-covers.pdf) · [HTML](../../reading/odd-lipschitz-margins-metric-covers/index.html) · [Notes](../../notes/odd-lipschitz-margins-metric-covers/index.html)
