# A quartic stability bound for diameter graphs in three dimensions

[PDF](../../preprints/near-diameter-parity-quartic-stability.pdf) · [Read online](../../reading/near-diameter-parity-quartic-stability/index.html) · [Overview and history](../../notes/near-diameter-parity-quartic-stability/index.html) · [Verification ZIP](../../verification/near-diameter-parity-quartic-stability.zip)

How close to the diameter must the designated edges of a separated point set in three-dimensional Euclidean space be to ensure exact diameter graph realizability?

For a finite set of diameter one and minimum separation s&gt;0, with 0≤ε&lt;1, the condition 2ε−ε²&lt;(√(1+s²)−1)² gives a parity embedding and exact diameter graph realization for every graph with at least one edge in which all edges have length at least 1−ε. In particular ε≤s⁴/12 is sufficient. The leading quartic constant 1/8 is sharp for excluding strongly avoiding edges, not for graph realizability itself.

## Reproduce the article

Run the following commands in this source directory, in a working copy. Use Tectonic with its TeX bundle in a writable `XDG_CACHE_HOME`, Python 3, Pandoc and lxml. The figure is supplied; to regenerate it, run `python3 -B make_figure.py` with Matplotlib and NumPy installed.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
sh compile.sh
python3 -B build_reader.py
```

The build produces `paper.pdf` and the MathML reader `index.html`. The reader uses the collection’s relative links.

## Verification

Run `unzip ../../verification/near-diameter-parity-quartic-stability.zip -d verification` and follow the [verification instructions](VERIFICATION-README.md) from the extracted directory.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
