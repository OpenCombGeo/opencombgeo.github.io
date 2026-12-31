# Exact edge and transversal bounds for intersecting lattice segments

[PDF](../../preprints/intersecting-r-segment-hypergraphs-covering.pdf) · [Read online](../../reading/intersecting-r-segment-hypergraphs-covering/index.html) · [Overview and history](../../notes/intersecting-r-segment-hypergraphs-covering/index.html)

How large can a pairwise intersecting family of segments of r consecutive lattice points on distinct lines be if no point belongs to them all? How many points suffice to meet every segment?

The maximum is r+1 for every r ≥ 2 except r = 4, when it is six. For r ≥ 5, at most ⌈r/2⌉ lattice points suffice to meet every segment, and this is sharp. This answers Question 3.9 and proves Conjecture 3.1 of Oliveros, O’Neill and Zerbib. The general matching-number problem remains open.
 
## Verification

The proof is analytic. It uses reduction modulo a prime, descent in the lattice and the geometry of projected lines. The optional checker verifies primality and the prescribed inequality for all 21 composite integers from 5 to 34. No geometric enumeration is used. The diagram shows affine intercepts, not an asserted lattice realization. Two independent AI reviews checked the mathematical argument and searched for prior work. No human or Lean verification is claimed.

## Reproduce the article
Use Python 3 (standard library only for the checker and vector diagram), Poppler, lxml, Pandoc, Latin Modern and a writable Tectonic cache containing the LaTeX dependencies. Run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B check.py > check.log
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
