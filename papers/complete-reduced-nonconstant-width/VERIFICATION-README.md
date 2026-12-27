# Exact finite verification: complete and reduced polytopes

This archive reproduces the finite arithmetic in the six-vertex example. The main width-ratio characterization and its reduction to a finite family of linear programs are proved analytically in the manuscript.

Requirements: Python 3 (standard library only). Run from the unpacked archive:

    python3 verify.py

Run without the optimization flag -O, because the checker uses assertions. It uses exact integer and Fraction arithmetic and no floating point, optimization library, downloaded data or external services.

Checks:
1. Full affine dimension; all 20 supporting triples and the eight outward facet normals.
2. All six unique antipodal maxima and opposite edge minima, rational point choices, and maxima of the eight inherited width-slab ratios.
3. For the matching lower bound at x_5, all nonincident edges, the opposite inherited slab tests, and the two normal cone exclusions. The remaining edge gives the exact maximum of two affine expressions at t=14/37.

Expected final line:

    PASS: exact m(K)=36/37 and width/diameter interval [36/37,1].

The checker validates the numerical and finite incidence data used in the proof. The logical conclusions about completeness, reducedness and the normal cones follow from the mathematical arguments in the paper.
