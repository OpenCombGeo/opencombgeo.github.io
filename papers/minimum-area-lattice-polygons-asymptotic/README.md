# The exact asymptotic minimum area of convex lattice polygons

Alexander Tolmachev, 27 December 2026.

This article establishes the exact algebraic minimum of the width-dependent cubic problems in Bárány–Tokushige, Combinatorica (2004), resolving Open Problem 5 in Bárány's survey (2008). The normalized limit is strictly between 0.0185067386955 and 0.0185067386956 and is attained by a special sequence with fifteen positive widths. The approximate value at width fifteen was already given by Bárány and Tokushige. The new contribution is a one-dimensional dual reduction, rigorous global minimization, and proof that the relaxed optimizer is feasible. It does not claim exact finite-n values or a uniqueness classification of asymptotic shapes.

## Reproduce the certificates

The separate verification.zip contains the three checker sources, standalone reproduction instructions and SHA256SUMS.txt. The same source bytes are also retained in certificate/. On the site the verification archive is linked from the result card and manuscript at verification/minimum-area-lattice-polygons-asymptotic.zip.

All certificate sources are complete and deterministic. No external data or network access is needed. Use a standard C++17 compiler supporting 64-bit integers and the GNU/Clang unsigned 128-bit integer type, and Python 3. Do not define NDEBUG, because assertions implement verification conditions. The primary C++ certificate requires GMP (C++ and C libraries and headers).

In certificate/:

    g++ -O3 -std=c++17 envelope_integer.cpp -lgmpxx -lgmp -o envelope_integer
    ./envelope_integer

Expected:

    tested 4462 endpoints, exact maximal upper numerator 563114645254898 / 1125899906842624, lambda 183/4096
    displayed quotient 0.50014627573249193

Every square-root floor is verified by exact integer comparisons; the floating-point initial guess is only an accelerator. Every layer contribution is rounded upwards to integer units of 2^-50. The final comparison with 500150/10^6 is exact. The bound for between-grid parameters and the analytic tail are proved in the manuscript. Runtime was approximately two minutes on one CPU.

An independent interval implementation is also supplied:

    g++ -O3 -std=c++17 -ffp-contract=off -frounding-math -fno-fast-math envelope_interval.cpp -o envelope_interval
    ./envelope_interval

This secondary checker assumes conforming IEEE 754 binary64, correct rounding of the indicated operations and square root, and round-to-nearest mode. It encloses every operation by adjacent binary64 values and uses exact integer rational comparisons for the active widths and grid. The expected output is:

    test count 4462 maximum rigorous upper 0.50014627573248238 at lambda 183/4096

It ran in approximately nine seconds on one CPU. The conclusion does not depend on the secondary binary64 checker.

Finally:

    python3 width15_exact.py

The third checker uses Python integers, rational fractions and integer square roots only. It isolates the first stationary root in the specified width-fifteen interval, gives the constant enclosure 0.0185067386955 < L < 0.0185067386956, and checks positivity, monotonicity and strict concavity of all fifteen reconstructed widths. The displayed approximations are lambda = 0.040489232428824413..., P = 0.50015910352007942..., L = 0.018506738695518773.... The exact rational root bracket is printed as well. Assertions must remain enabled (do not use Python -O).

## Manuscript and reader

- The complete LaTeX inputs are paper.tex, opencombgeo-journal.sty, and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice in this directory (standard LaTeX with Latin Modern, AMS and hyperref packages).
- Run python3 make_figure.py to regenerate the illustrative plot using NumPy and Matplotlib. The plot is not used for any certificate.
- Run python3 build_reader.py after the TeX passes (Pandoc and lxml) to regenerate the native-MathML reader index.html and citation.bib.
- The full source, including certificate/ and this README, accompanies the paper. Card metadata, the two approved reader-bound integration sidecars, and publication paths are supplied. Collection paths: preprints/minimum-area-lattice-polygons-asymptotic.pdf, reading/minimum-area-lattice-polygons-asymptotic/, papers/minimum-area-lattice-polygons-asymptotic/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
