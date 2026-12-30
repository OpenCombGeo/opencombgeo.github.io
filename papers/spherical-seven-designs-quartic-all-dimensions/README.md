# Spherical seven-designs from variable-order toric fibres

Alexander Tolmachev, OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, 31 December 2026.

Collection: https://opencombgeo.github.io/

The theorem constructs distinct, antipodal, equal-weight spherical 7-designs of size O(d^4) in every ambient dimension d. It does not improve the cubic bound in prime dimensions or the weighted all-dimensional cubic bound.

## Exact arithmetic checks

Run `python3 check_moments.py` with SymPy installed. This regenerates the uniform latitude endpoint polynomials and the 15 Bernstein positivity checks for dimensions 3, 5 and 7. It also checks the support-count identity for n=1,...,20 as a finite smoke test. All proof-relevant arithmetic is exact rational arithmetic; the symbolic support count and the finite-field B3 construction are proved for arbitrary dimensions in the article. The exact checks do not claim to enumerate all design points.

Expected final lines:

```
PASS: uniform d>=9 endpoint polynomials and height inequalities
PASS: exact endpoint and 15 Bernstein positivity checks for dimensions 3, 5, 7
PASS: support-count finite smoke n=1..20; all-n identity follows by indicator expansion
```

## Typesetting and reader

Generate the explanatory figure using `python3 make_figure.py` (Matplotlib and NumPy). Set `XDG_CACHE_HOME` to an ordinary writable Tectonic cache that contains the required LaTeX packages, and run `./compile.sh`. Alternatively compile the ordinary LaTeX article twice with a standard TeX installation. For HTML run `python3 build_reader.py`, requiring Pandoc and lxml; `paper.aux` supplies reference numbers. The MathML reader is generated from the same TeX manuscript. Private deployment fixtures are not required for checking the mathematics. No human verification or Lean formalization is claimed.
