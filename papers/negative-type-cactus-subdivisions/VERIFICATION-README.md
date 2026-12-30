# Exact integer verification of the small odd subdivision cases

This verification package accompanies Alexander Tolmachev, *Negative type of
subdivided graph metrics: a sharp cactus characterization*, dated December 29,
2026. The proof in the manuscript reduces the cases of replacement length
5 or 7, with both antipodal distances half-integral, to the finite matrix
calculation verified here. All other cases are treated analytically.

## Run

No external packages or network access are required. With Python 3:

```sh
python3 subdivision-odd-length-exact-certificate.py > replay.txt
diff -u verification.txt replay.txt
```

The expected last line is:

```text
PASS: 38 exact integer checks, 19 normalized arrays per edge length, ten observed blocks.
```

The script generates all four-entry arrays in `{0,1,2}^4`, keeps precisely
those with minimum zero and differences at most one on adjacent
positions of a 2-by-2 array, and computes nine mixed Gram entries by
the minimum formula in the manuscript. For each of the 19 normalized
arrays and each of the two lengths, it substitutes a recorded
eight-component integer vector into the twice-Gram quadratic form and
asserts that the value is exactly -2. It also checks that precisely ten
mixed blocks occur and that all 38 cases have been covered. The output
records each array, mixed block, vector and quadratic value. The
completeness of the reduction from actual graphs to these (possibly
overinclusive) finite patterns is justified in the paper.

The script uses Python's exact integer arithmetic: it performs no
floating-point estimation, optimization or graph search. It is not a
formal proof-kernel implementation. No human verification or Lean
formalization is claimed.
