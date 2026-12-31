# Exact finite certificate for the ten-body classification

The proof in the paper reduces every fourteen-contact packing of ten strictly convex positive homothets to a 3+7 partition with one of two path types. This is a finite exhaustive graph certificate, not a floating-point geometric search. The remaining geometric necessity and sufficiency are analytic. All scripts require only Python 3 standard library.

Run from the extracted archive (or from the manuscript's code directory):

    python3 -B n10_verify_fixed_body_strict.py
    python3 -B n10_certificate_strict.py
    python3 -B independent_strict_type_checker.py
    python3 -B verify_n10_rational_example.py

The shared generator n10_cuts_corrected.py and strict witness module n10_witness_strict.py are imported by the author's checks. The independent checker uses its own implementation. It must report 5010 candidate instances, 166 pair-separable instances, 40 valid wall subsets, and type counts 20 and 30. All 40 subsets have four cuts; 30 have one 3+7 cut and 10 have two. Candidates may be repeated under relabeling; this does not affect coverage. Each retained crossing cut uses a common pair order checked separately on each side, never a path constraint on the union of the two identified side graphs. The signed-wall test uses an endpoint actually supported by the unchanged wall, certified by an incident crossing edge; mere sign membership is not sufficient. The exact rational example verifies all prescribed eight support inequalities with fractions.

The SHA256SUMS.txt inside the verification archive binds these files. No third-party graph or geometry library is needed.
