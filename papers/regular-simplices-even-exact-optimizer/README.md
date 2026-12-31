# Exact regular simplex counts in even dimensions

[PDF](../../preprints/regular-simplices-even-exact-optimizer.pdf) · [Read online](../../reading/regular-simplices-even-exact-optimizer/index.html) · [Overview and history](../../notes/regular-simplices-even-exact-optimizer/index.html)

Which allocation of the points maximizes the number of regular simplices in the orthogonal-circle construction of Clemen, Dumitrescu and Liu?

For every fixed r≥k≥4 and sufficiently large n, the maximum regular-simplex count in dimension 2r has an explicit exact formula. The unique unordered optimal allocation balances blocks of four when r&lt;2k−3, and blocks of two when r≥2k−3, with at most one incomplete block. The equality case follows from the next coefficient of an exact generating polynomial. This completes the integer optimization left open in their Theorem 5, with no claim for triangles or odd dimensions.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

Run `python3 -B check.py 12` to check the integer polynomial calculations against `check.log`.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
