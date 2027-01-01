# Five Equally Spaced Points in Two-Colored Euclidean Space

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The diagonal threshold is five for two colors in sufficiently high dimension. All consecutive spacings are one. For three red points versus sixteen blue points the paper also determines the exact grid denominators for the quadratic-list obstruction. This does not determine the least dimension or the thresholds for unequal lengths. The argument uses the [radial transfer theorem from OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/preprints/fixed-palette-radial-transfer.pdf).

## Replaying the certificate

The [verification archive](https://opencombgeo.github.io/verification/monochromatic-five-point-lines.zip) contains verify.cpp, ramsey113verify.cpp and README.txt. Extract the archive and run in its directory:

    c++ -std=c++17 -O3 verify.cpp -o verify
    ./verify

    c++ -std=c++17 -O3 ramsey113verify.cpp -o checkmesh
    ./checkmesh

Compare both outputs with README.txt. The check uses integer arithmetic, with no external solver. The diagram shows two examples of possible label trajectories, not colors.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/monochromatic-five-point-lines.pdf) · [HTML](../../reading/monochromatic-five-point-lines/index.html) · [Notes](../../notes/monochromatic-five-point-lines/index.html)
