# A counterexample to the three-dimensional affine rational chromatic conjecture

Alexander Tolmachev · 27 December 2026.

**Statement.** The affine rational chromatic number in dimension three is at least six, contradicting the proposed value four in Sokolov's 2018 question. The unit-distance graph of the finite set defined by Equation (2) in the paper with integer inputs in [1,10000000]^3 requires at least six colors and has no K4. This is a rational affine three-space inside Euclidean five-space, not the standard metric of Q³. No exact chromatic number or lower bound of seven is claimed.

**Exact reproducibility (required).** The public archive at verification/affine-rational-three-chromatic-counterexample.zip contains identical copies of prepare.py, check.cpp, weights.json, data.txt, this README and its own SHA256SUMS.txt. Extract it and, in that directory, run:

    sha256sum -c SHA256SUMS.txt
    python3 -B prepare.py
    g++ -std=c++17 -O3 check.cpp -o check
    ./check
    sha256sum -c SHA256SUMS.txt

Python's standard library suffices; assertions must remain enabled (do not use -O or PYTHONOPTIMIZE). The C++17 checker assumes a compiler with a signed integer type long long of at least 64 bits, as on conventional GCC-based platforms. Both steps are offline. The generator reconstructs the orbit weights and rational cosine brackets and thresholds using exact Fraction arithmetic, checking every table entry. The checker verifies the header, complete shell enumeration, weight sum and nonnegativity, table-entry ranges, all four refinement levels and exact thresholds, and that no unexpected input remains. It evaluates all candidates using signed integer arithmetic; it does not invoke trigonometric floating-point calculations or a solver. A single diagnostic floating-point division displays an approximate minimum, but has no bearing on the proof. The maximum possible absolute evaluation sum 8796093022208000000 fits in signed 64-bit arithmetic. A typical run finishes in under two minutes (machine dependent).

Expected exact output, excluding diagnostic decimal minima and locations:

| first grid denominator | tested | retained | smallest numerator | threshold |
| --- | ---: | ---: | ---: | ---: |
| 2048 | 67831425 | 9092 | -2141004863935463424 | -1584636773793792000 |
| 4096 | 131646 | 972 | -2148690787071377408 | -2037621605793792000 |
| 8192 | 13094 | 2 | -2156361196697239552 | -2150867813793792000 |
| 16384 | 36 | 0 | -2156361196697239552 | -2179179365793792000 |

The final line must be PASS. The proof that this finite calculation bounds the global Fourier minimum by -249/1000, and the conversion to a finite ordinary chromatic obstruction, are in the paper. Do not materialize the enormous finite graph: its exact vertex and edge conditions, together with the spectral argument, are a finite witness and certify the result.

**PDF and HTML.** The ready PDF and native MathML reader are included. Run python3 make_figure.py with NumPy and Matplotlib to regenerate the illustrative figure; it is not part of the proof. Compile paper.tex with pdflatex -no-shell-escape paper.tex twice, using a standard TeX Live installation with Latin Modern, AMS, graphicx, geometry, hyperref and microtype. With Pandoc and Python lxml installed, run python3 build_reader.py to generate the reader and citation. The reader uses the site's regular math fonts and Notes navigation. The complete package includes the site card, reader excerpt metadata, literal card math spans and exact SHA-256 manifest.
