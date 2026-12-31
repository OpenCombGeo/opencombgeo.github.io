# Sharp vertex thresholds for ε-t-nets with bounded dual shatter growth

[PDF](../../preprints/epsilon-t-net-sharp-vertex-threshold.pdf) · [Read online](../../reading/epsilon-t-net-sharp-vertex-threshold/index.html) · [Overview and history](../../notes/epsilon-t-net-sharp-vertex-threshold/index.html)

The proof uses analytical inequalities, finite combinatorial identities and probability estimates. It gives the worst-case threshold up to multiplicative constants over the stated range of tuple sizes. The lower examples have a fixed uniform shatter constant, not every possible prescribed constant. They are finite hypergraphs and need not be real Euclidean hyperplane systems. The proof does not claim optimal constants or an efficient algorithm to construct all examples.

Two independent mathematical and bounded priority reviews of the constituent results were conducted. The schematic preview illustrates common membership in a block and is not part of the proof. There is no numerical certificate. No human verification or Lean formalization is claimed.

## Reproduce the article
Use Python 3, Matplotlib, lxml, Pandoc, Latin Modern and a writable Tectonic cache containing the LaTeX dependencies. Run from this source directory, in a working copy:

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
