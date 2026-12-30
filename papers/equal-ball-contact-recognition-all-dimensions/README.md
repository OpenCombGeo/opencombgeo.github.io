# Recognizing contact graphs of equal balls is NP-hard in every fixed dimension

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This paper solves the equal-ball contact-graph recognition conjecture of Hliněný and Kratochvíl. The new cases are dimensions nine, ten and all dimensions at least eleven, other than the previously established dimension twenty-four. Together with the known dimensions two through eight and twenty-four, these exhaust all fixed dimensions at least two. The proof concerns faithful equal-radius contact graphs and NP-hardness only.

## Reproduction

The proofs include analytic rigidity, nonoverlap and polynomial-time arguments and finite exact-arithmetic calculations. The autonomous standard-library Python checkers are included in the verification archive. The dimension-nine checker illustrates the finite-patch construction for two small comb sizes; the dimension-ten checker verifies the exact affine orientation equations, pinning and pair lattices; the dimensions eleven through thirteen checker verifies all finite root and difference inequalities and the multiplicity identities for the uniform higher-dimensional construction. Each checker uses integers or rational numbers for all assertions; decimal values printed in diagnostic summaries are for display only. For the unbounded dimensions and distances, the proof in the paper supplies the argument.

To regenerate the figure, PDF and MathML reader, use Python 3, NumPy, Matplotlib, lxml, Pandoc (native MathML) and standard Tectonic:
```sh
export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
export MPLCONFIGDIR="$PWD/mpl"
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

The tested TeX engine is Tectonic 0.17.0; it automatically reruns LaTeX until auxiliary files stabilize. Tectonic may need its standard public TeX bundle on the first run. The reader uses the actual LaTeX auxiliary labels and corresponding MathML. The included checksums bind the manuscript and generated outputs. No human verification or Lean formalization is claimed.

The separate `build_integration.py` prepares reviewed formula spans and excerpts with the current public presentation tools. The `author_fixture.py` reproduces an isolated Notes preview with the canonical site fixture; the preview is a review aid rather than the deployed Notes payload.
