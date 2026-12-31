# Exact rational certificates

Run `python3 -B verify_ranks.py` and `python3 -B verify_constant.py`. The first checks all 2720 rank intervals; the second checks an adaptive partition of 5742 intervals of maximum depth 20. Both use only Python standard-library exact Fraction and integer square root arithmetic for all assertions. Floating point is used only for display. See `verification.log` for expected results. The analytic manuscript establishes why these tests suffice; this archive does not purport to formalize the whole proof. The illustration is not used by these scripts.
