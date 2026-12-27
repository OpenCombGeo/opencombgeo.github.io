# Exact verifier: four-dimensional tropical equilateral sets

This standalone C++17 program verifies the finite reduction in the proof. It requires no library beyond the standard library and performs no floating-point arithmetic, optimization, or randomized search.

```sh
set -e
c++ -std=c++17 -O2 -Wall -Wextra verify_tropical4.cpp -o verify_tropical4
./verify_tropical4
```

The program generates (rather than accepts as data) all 37 unoriented signed simple-path/cycle directions on the four nonbase coordinates, checks the determinant distribution of all six-row subsets by fraction-free Bareiss elimination, and requires the maximum absolute determinant to equal 6. It then enumerates every tuple of six numerators in [0,d] for d=1,...,6, keeps primitive common denominators and checks spanning rank for the integer-valued hyperplane directions. Because all nonzero six-row minors have magnitude at most six, exact rank modulo seven is equivalent to rational full rank. No symmetry reduction is used.

For each surviving parameter, it enumerates all integer grid points with the four nonbase coordinates in [0,d], tests every difference inequality, and identifies vertices by connectivity of the tight-equality graph to the base coordinate. Two vertices are diametral exactly when their upper/lower active-width-one facet masks have opposite bits in at least one coordinate. A depth-first increasing-index clique search maximizes the clique size, pruning only when the current size plus number of remaining vertices cannot exceed the recorded maximum. This gives a fully exhaustive count.

The program expects the following counts (these are independently produced and checked with runtime error conditions):

- 37 directions, determinant absolute values 0,...,6 with frequencies 1195252, 918626, 185524, 17607, 7100, 360, 315.
- 184819 parameter grid tuples, 2503 primitive full-rank parameters, by denominator 64, 237, 472, 716, 384, 630.
- Largest vertex count 62; maximum clique 10. Maximum clique size/frequency: 2/54, 3/976, 4/656, 5/726, 6/40, 7/50, 10/1.
- The only parameter with maximum clique at least eight is the all-one-half parameter.
- The explicit seven-point example has every pair at tropical distance two, and the three-cycle of putative radius-one center constraints has sum -1.

The final line must be `PASS`. All essential checks are runtime checks and remain enabled under optimization. The proof in the paper establishes why this finite enumeration suffices for arbitrary real coordinates.
