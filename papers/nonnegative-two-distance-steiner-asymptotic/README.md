# The Steiner asymptotic for two-distance spherical codes with a fixed nonnegative angle

[PDF](../../preprints/nonnegative-two-distance-steiner-asymptotic.pdf) · [Read online](../../reading/nonnegative-two-distance-steiner-asymptotic/index.html) · [Overview and history](../../notes/nonnegative-two-distance-steiner-asymptotic/index.html)

What is the asymptotic maximum size of a unit-vector code in dimension d whose distinct inner products are 0 and 1/m for a fixed integer m≥2?

The maximum is d²/[m(m−1)]+O\_m(d^{5/3}), with a classical matching design construction. Every such code becomes exactly a normalized m-block incidence representation after deleting O\_m(d^{5/3}) vectors, on a ground set of size at most d+O\_m(d^{2/3}). Asymptotically extremal codes cover almost every ground-set pair. The leading coefficient for m=2 was already known.

The Larman–Rogers–Seidel construction is credited through Jiang et al.’s first footnote, which cites Theorem 3 and Wilson’s existence theorem. The original Larman–Rogers–Seidel publisher text was not accessible.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
