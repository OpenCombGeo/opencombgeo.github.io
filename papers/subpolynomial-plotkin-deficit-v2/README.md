# Small codes near the Plotkin threshold and spherical interval codes

[PDF](../../preprints/subpolynomial-plotkin-deficit-v2.pdf) · [Read online](../../reading/subpolynomial-plotkin-deficit-v2/index.html) · [Overview and history](../../notes/subpolynomial-plotkin-deficit/index.html) · [First edition](../../preprints/subpolynomial-plotkin-deficit.pdf)

How many words or spherical points can be packed just below the Plotkin or orthoplex threshold while avoiding a fixed antipodal neighborhood?

We retain the Hamming upper coefficient q (sharp for prime-power q) for subpolynomial deficit and the spherical staircase. The new sharp spherical threshold for at least 2d−o(d^{3/4}) points with lower inner-product endpoint −b, 0&lt;b&lt;1, is a≥(1/2−o(1))d^{−3/4}. Projective-plane configurations attain it along infinitely many dimensions. For any fixed η&gt;0, from a≥(1/2+η)d^{−3/4} up to a=o(d^{−2/3}), the largest interval code has (2+o(1))d points. At the sharp threshold the gap matrix is asymptotically bipartite in squared entry mass. No new polynomial Hamming bound is claimed.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
cp ../subpolynomial-plotkin-deficit/card.json ./card.json
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
