# Exact dimension-free degrees of Steiner minimal trees in ℓp for 1 < p < 2

Alexander Tolmachev · 1 January 2027 · v2 (first published 27 December 2026)

This revision determines the degree maxima over all dimensions throughout q = p/(p−1) > 2. At a nonterminal, Swanepoel’s simplex bound is exact. A terminal admits one additional edge on the half-open interval from Q∗ (included) to Q₃ (excluded), where its maximum is four rather than three. The statement does not determine all fixed low-dimensional maxima. The first edition treated q ≥ 10000 exactly and established the linear upper bound and asymptotic retained here.

## Proof and exact checks

Sections 1–3 give the degree formula, the dual criteria and the attaining stars. Sections 4–6 prove necessity by comparing dual pair sums with sums omitting one vector. Section 7 explains how two finite checks complete the argument.

Extract the [verification archive](../../verification/steiner-lp-degree-v2.zip) in a separate directory. Its README explains the output, the scaling conventions and how the two programs correspond to Section 7. Run the following in the extracted directory with Python 3.8 or later, standard library only. Keep assertions enabled.

    sha256sum -c SHA256SUMS.txt &&
    python3 -B boxes.py > actual.txt &&
    python3 -B intervals.py >> actual.txt &&
    diff -u expected.txt actual.txt

Both programs must exit successfully and the diff must be empty.

## Manuscript and HTML reader

The supplied figure shows the simplex matrix and the limiting pair constraint. Run the following from the source directory with a populated local Tectonic bundle and cache, Python with lxml, and Pandoc. The reference build used Tectonic 0.17.0 and Pandoc 3.1.11.1.

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux for the MathML reader. To regenerate the illustration before compilation, use `python3 -B make_figure.py` with NumPy and Matplotlib. The supplied illustration is sufficient; it is not part of the proof. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/steiner-lp-degree-v2.pdf) · [Reader](../../reading/steiner-lp-degree-v2/index.html) · [Notes and history](../../notes/steiner-lp-degree/index.html) · [First edition](../../preprints/steiner-lp-degree.pdf) · [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)
