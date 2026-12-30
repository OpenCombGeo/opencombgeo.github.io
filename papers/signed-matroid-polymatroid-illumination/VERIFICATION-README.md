# Exact arithmetic verification

Run in Python 3 (normal mode, not optimized mode):

    python3 -B check-dense-inequalities.py

The checker evaluates the finite integer comparisons in the dense simple matroid lemma for nullities 3 through 11, including the values in the printed table for nullities 4 through 9 and the truncated exponential comparison for nullity 10. The integer recurrence is cross-checked against the direct rational Taylor sum using fractions.Fraction. All comparisons are exact. No sampling, numerical optimization, external packages or floating-point comparison is used. Monotonicity for subsequent nullities and the geometric/combinatorial arguments are established analytically in the manuscript, not by this checker.
