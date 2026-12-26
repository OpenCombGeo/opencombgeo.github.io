# Few-colorings of finite projective spaces by field traces

Alexander Tolmachev, 26 December 2026.

The paper proves a field-trace coloring theorem for finite projective spaces. Short Frobenius orbits are accommodated by relative trace weights. The resulting coefficient strictly improves the earlier 2/q bound for every nonprime prime power q≥8, yields near-quadratic dependence on q in Ramsey lower bounds when q ranges over fixed-characteristic extension fields, and gives the exact value χ₈(6)=2. The earlier norm-block method, projective lifting, and recursive inequality are explicitly credited. Neither the maximal two-color dimension nor the fixed-field growth problem is claimed solved.

## Reproduction

The proof is analytic. The standard-library program `verify_orbits.py` enumerates the integer exponent orbits and reproduces the dimensions in Table 1, including a direct check of the coefficient comparisons; it is not needed for the proof.

Run these commands from this directory:

1. `python3 verify_orbits.py` (Python 3, no dependencies).
2. `python3 make_figure.py` (Matplotlib).
3. `pdflatex -halt-on-error paper.tex` twice, using the supplied style file.
4. `python3 build_reader.py` (Pandoc and lxml), to produce the native MathML reading edition using the compiled equation labels from `paper.aux`.

Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
