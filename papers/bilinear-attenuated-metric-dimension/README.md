# Resolving sets for bilinear forms graphs and attenuated spaces

[PDF](../../preprints/bilinear-attenuated-metric-dimension.pdf) · [Read online](../../reading/bilinear-attenuated-metric-dimension/index.html) · [Overview and history](../../notes/bilinear-attenuated-metric-dimension/index.html)

This manuscript gives a strict universal separation from the earlier entropy coefficient, a scalar-multiplication resolving construction with sufficient field-size threshold, the sharp binary rank-two leading constant from the new upper bound combined with the earlier Latin square graph lower bound, and a stronger lower coefficient for attenuated-space class dimension in the joint limit. All proofs are analytic. The schematic binary domain illustrates the dependence of three evaluations, not a computational certificate. Prior rank-two negative results, the earlier Latin-square lower bound, classical linear-set slope polynomials and first-row Moore cofactor identities, and earlier incidence bounds are credited.

## Reproduce the article
Use Python 3 with Matplotlib, Pandoc, lxml, and a writable Tectonic cache containing the LaTeX dependencies. Run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

Two independent mathematical and bounded priority reviews of the exact strengthened proof passed. Additional historical attribution was refined during the final article review. No human verification or Lean formalization is claimed. See the manuscript for the complete mathematical proof.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
