# The maximum sphericity of a graph and Maehara's conjecture

Alexander Tolmachev, 2 January 2027. [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[Paper](https://opencombgeo.github.io/preprints/sphericity-complete-bipartite-graphs.pdf) · [Section 4](https://opencombgeo.github.io/reading/sphericity-complete-bipartite-graphs/#cutsection)

This archive checks the arithmetic in the proof of Theorem 9. It does not check the geometric deductions. Using Python 3.9 or later (standard library only), run from this directory:

    sha256sum -c SHA256SUMS.txt
    python3 -I -B verify.py > actual.txt
    diff -u verification.txt actual.txt

Run without optimization so that assertions remain active. A successful check prints six PASS lines, matching verification.txt. The last line covers the entire range d ≥ 11 using the substitution d = 11 + w. A failed assertion terminates the script with a nonzero exit status.

For each column of (5), the checker reconstructs coefficients of the denominator-cleared polynomials by exact interpolation. The interpolated polynomials are exactly D₀ and F₀ in the paper. The script also checks the small-dimensional cubic inequality for 2 ≤ d ≤ 5. The checker uses rational lower and upper bounds on square roots to check the two half-interval comparisons and the bounds on q and r, then checks the final rational inequality.
