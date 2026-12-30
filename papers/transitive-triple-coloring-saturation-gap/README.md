# Saturation below the Ramsey maximum for transitive triple colorings

Alexander Tolmachev, OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, 30 December 2026.

Collection: https://opencombgeo.github.io/

The article gives a negative answer to the transitive saturation question of Damásdi–Dong–Scheucher–Zeng (2023 preprint Problem 24, SoCG 2024 Problem 22 and 2026 journal Problem 24). The supplied table is saturated for red and blue monotone paths on five vertices (three hyperedges), and its order is 19 rather than the Ramsey maximum 20. The theorem supplies an infinite family of strict gaps through a concatenation recurrence.

## Exact verifier

Run `python3 verify.py` or extract the accompanying verification archive and run the same command. It uses only Python 3 standard library modules. No solver, internet connection, floating-point operation, or external data is needed.

- `counterexample-19-5-5.json`: all 969 old triples and Boolean colors (true = red).
- `witness-table.hex`: compact representation of the exact same table. Expand every hex digit to four bits and discard three trailing zero padding bits; read in lex order.
- `unsat-certificates-19-5-5.json`: one complete proof tree per insertion gap, with sorted-clause indices, forced signed literals, branch variables and contradiction leaves.
- `verify.py`: checks the table, builds every extension CNF directly from forbidden assignments, and checks all proof-tree steps.

Expected last line: `PASS: 969 triples, 3876 quadruples, 11628 five-sets; 22 conflict leaves, 3049 forced literals, 2 binary splits`.

## Typesetting and reader

Run `MPLCONFIGDIR=/tmp/ocg-saturation-mpl python3 make_figure.py` (Matplotlib). Set `XDG_CACHE_HOME` to an ordinary writable Tectonic cache that contains the required LaTeX packages, then run `./compile.sh`. Alternatively compile the ordinary LaTeX article twice with a standard TeX installation. For HTML run `python3 build_reader.py`, requiring Pandoc and lxml; `paper.aux` supplies reference numbers. The MathML reader is generated from the same TeX manuscript. Private deployment fixtures are not required for checking the mathematics. No human verification or Lean formalization is claimed.
