# Forced rhombi and mixed directions in Davidson's degree-twenty unit-distance graph

Alexander Tolmachev, 1 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/davidson-degree-twenty-rhombi.pdf) · [Read online](../../reading/davidson-degree-twenty-rhombi/index.html) · [Overview](../../notes/davidson-degree-twenty-rhombi/index.html)

For every unit-modulus root of Davidson’s degree-twenty polynomial, the proposed character fails. Any proper four-coloring must exhibit all three cyclic orders on rainbow rhombi, and at least 216 of every 2046 consecutive directions must realize all three nonzero binary color differences. On finite additive quotients whose orders have no prime divisor above seven, every four-color assignment has conflict rate at least 1/62. A proper coloring of the original graph could not extend continuously almost everywhere to the joint space of nonexpanding embeddings and local completions. Ordinary four-colorability remains open.

## Computational checks

Extract the [verification archive](../../verification/davidson-degree-twenty-rhombi.zip) into an empty directory and run the following there with assertions enabled. The complete source archive includes the same five files inside `verification.zip`. Use Python 3.10 or later with NumPy and a C++17 compiler with at least 32-bit int.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -IB check.py
    python3 -IB directions.py
    python3 -IB periods.py
    c++ -std=c++17 -O3 -Wall -Wextra -pedantic binary.cpp -o binary
    ./binary

Require a successful exit and PASS from each check. The first uses floating-point suggestions but accepts only exact integer exclusions; intermediate counts may vary. The second verifies the minimum slice count 216. The third checks the algebra, root brackets and rational estimates. The last must print:

    orbits, Walsh min/max, R, K: 1025 -61 63 638 244776

These checks verify the finite computations, not the analytic arguments or the external plane graph and categorical product theorems. See the enclosed verification README for details.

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

[PDF](../../preprints/davidson-degree-twenty-rhombi.pdf) · [HTML](../../reading/davidson-degree-twenty-rhombi/index.html) · [Notes](../../notes/davidson-degree-twenty-rhombi/index.html)
