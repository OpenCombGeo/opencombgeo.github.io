# Universal closed circle graphs and exponential Borsuk gaps in smooth norms

This archive contains one OpenCombGeo research note, its LaTeX source and PDF, native MathML reader, publication card, figure source, and reader-derived site integration sidecars.

The note concerns strict-diameter covers of individual compact normed sets and the abstract coloring of their exact diameter graphs. For any fixed positive separation, one smooth positively curved norm realizes every nonempty compact symmetric circle relation separated from the diagonal as the exact diameter graph of an analytic circle. The ambient dimension has optimal worst-case logarithmic order in the inverse separation. Perturbing nonzero torsion points by a compact independent Rajchman construction produces analytic circles and full-dimensional compact convex sets with bipartite exact diameter graphs and exponentially large strict fractional Borsuk numbers. The approximation to a given large fractional number can use one fixed norm, with a larger dimensional bound.

There is no claim of a single finite-dimensional norm for all arbitrarily small separations, a common diameter of the union of carrier circles, or an exact limiting fractional number. The ambient norm is smooth, not claimed analytic. The results do not assert that subsets of smaller diameter are two-partitionable at their own threshold, nor compare global space-level finite and compact Borsuk suprema.

## Build and verification

The proofs are analytic. The figure illustrates the choice of sparse harmonics and neighborhoods of nonzero torsion points; it is not a computational certificate or an explicit drawing of the entire compact connection set. To regenerate it and the manuscript, use Python 3 (Matplotlib, NumPy) and LaTeX:

```sh
python3 code/make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

The included journal style and figure PDF are sufficient to compile the supplied manuscript. Native MathML is generated from the same source with Pandoc, Python 3 and lxml; run

```sh
python3 build_reader.py
python3 build_integration.py /path/to/public/site/tools
```

The latter requires the existing public OpenCombGeo tools directory, including math_markup.py and collect_note_public_excerpts.py. The integration JSON files contain the literal card math spans and exact reader-derived Notes excerpts. They can be additively merged into the corresponding site registries; they do not themselves perform a site update. Author QA used an isolated one-card fixture with the actual public renderer. See release-manifest.json for the scope, review status, measured checks and installation locations. The SHA256SUMS.txt checks the exact supplied payload; fresh LaTeX PDF bytes may depend on the compiler configuration.

## Antecedents and scope

The paper credits the existing fractional Borsuk invariant, earlier ordinary and measurable circle colorings, classical lacunary harmonic constructions of Barvinok--Lee--Novik, and smooth convex interpolation of Ghomi. It also cites earlier public OpenCombGeo results on near-Euclidean diameter graphs and compact countable universal carriers in one smooth norm, as well as the earlier weighted strict-cover convexification. The classical positive Rajchman measure theorem of Rudin, operator independence bound of Bachoc--DeCorte--de Oliveira Filho--Vallentin and finite missing-difference results of Candela and collaborators are explicit inputs. The Cantor parameterization, Fejér kernel and Danzer--Grünbaum bound are classical. No unpublished manuscript dependency is needed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
