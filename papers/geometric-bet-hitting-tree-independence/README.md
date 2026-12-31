# Hitting maximum independent sets in geometric graphs via tree-independence

[PDF](../../preprints/geometric-bet-hitting-tree-independence.pdf) · [Read online](../../reading/geometric-bet-hitting-tree-independence/index.html) · [Overview and history](../../notes/geometric-bet-hitting-tree-independence/index.html)

The paper proves a weighted hitting bound by cutting a decomposition tree and charging each boundary bag only its maximum independent weight. Applications include disk graphs and even-hole-free graphs with independence number at least a fixed positive fraction of their order. The proof concerns maximum independent sets, not arbitrary inclusion-maximal sets. No matching geometric lower bound is claimed. The result uses earlier separator and tree-independence theorems. The general counterexample report is contextual and its formalization was not replayed. Two independent mathematical and bounded priority reviews of the argument were conducted. No human verification or Lean formalization is claimed.

## Reproduce the article
All proofs are analytical and independent of the schematic preview. The source-only build uses Python 3, Matplotlib, lxml, Pandoc, Latin Modern fonts and a writable Tectonic cache containing the LaTeX dependencies.

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The preview does not enter the PDF.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
