# Exact certificate: 19-vertex transitive saturation

Companion to *Saturation below the Ramsey maximum for transitive triple colorings*, Alexander Tolmachev, OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, 30 December 2026.

Collection: https://opencombgeo.github.io/

Extract every file into one directory and run `python3 verify.py`. Python's standard library suffices; no solver, network, floating point or other data is needed.

- `counterexample-19-5-5.json`: all 969 old triples and Boolean colors (true = red).
- `witness-table.hex`: compact representation of the exact same table. Expand each of the 243 hex digits to 4 bits, discard the last 3 zero padding bits, read the 969 bits on triples of {0,...,18} in lexicographic order (1 red, 0 blue).
- `unsat-certificates-19-5-5.json`: one complete proof tree per insertion gap, with sorted-clause indices, forced signed literals, branch variables and contradiction leaves.
- `verify.py`: checks the table, builds every extension CNF directly from forbidden assignments, and checks all proof-tree steps.

Expected last line: PASS: 969 triples, 3876 quadruples, 11628 five-sets; 22 conflict leaves, 3049 forced literals, 2 binary splits.

This verifies a $(5,5)$-saturated transitive ordered triple coloring of size 19; five vertices mean three path hyperedges. The result is not geometric saturation, unrestricted saturation, or an exact minimum. No human verification or Lean formalization is claimed.
