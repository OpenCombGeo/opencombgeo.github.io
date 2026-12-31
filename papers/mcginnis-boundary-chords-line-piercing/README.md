# Line piercing of boundary chords and chord-spanning caps

[PDF](../../preprints/mcginnis-boundary-chords-line-piercing.pdf) · [Read online](../../reading/mcginnis-boundary-chords-line-piercing/index.html) · [Overview and history](../../notes/mcginnis-boundary-chords-line-piercing/index.html)

This manuscript gives an exact reduction of line piercing of boundary chords to simultaneous complementary-arc piercing, a sharp short-arc inequality, and the sharp cycle-avoidance bound in the specified common-boundary subclass. It does not claim the general McGinnis conjecture. The proofs are analytic. The figure illustrates the constructions and is not required for mathematical verification.

## Reproduce the article
Use Python 3 with Matplotlib, Pandoc, lxml, and a writable Tectonic cache containing the LaTeX dependencies. Run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

Two independent mathematical and bounded priority reviews of the exact proof passed. No human verification or Lean formalization is claimed. See the manuscript for the complete mathematical arguments.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
