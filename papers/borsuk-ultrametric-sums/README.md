# Borsuk partitions in sums of bounded-branching ultrametrics

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Let each ultrametric factor have a finite cap q_i on the cardinality of its equilateral sets. Every compact subset of positive diameter of the sum of d factors admits a partition into strictly smaller-diameter sets with a number of parts depending only on d and these caps, not on the number, depth or relative scales of the distance levels. For one or two factors (when positive diameter is possible), the sharp universal number is the largest q_i. In three factors with all caps at least two, it is max(4,q_1,q_2,q_3). Sharpness refers to the supremum over the specified factor spaces and compact subsets, not equality for each fixed product. All conclusions extend to finite ℓ_p product metrics for 1 ≤ p < ∞ by taking coordinate powers.

The proof first partitions the compact set into finitely many top cells. In low rank, exclusion of internal diametral pairs and a strict diameter argument for entire arms of a star give the sharp bounds. The intersecting tripartite tuple classification and parity construction are classical; their geometric use is the new part. For arbitrary rank, the proof orients near-diameter edges inside each cell by their radius-bin vectors, refines by their comparison signatures, and bounds the lengths of monochromatic directed paths through a multicolor triangle Ramsey argument for the residual ultrametric coordinates. Longest-path colors give a finite palette and a positive strict diameter margin even if the classes are not closed. The explicit bound is not asserted optimal for d ≥ 4. Compactness cannot in general be replaced by boundedness.

Prior work includes the complete multipartite graph structure and distance-spectrum characterization for ultrametrics, the one-factor minimal-spanning-tree partition formulation, the characterization of maximum rather than sum ultrametric products, and the classical star/truncated-Fano classification of intersecting tripartite hypergraphs of Haxell, Narins and Szabó. The bibliography and introduction identify the precise prior results, including the related Ryser poset of Abu-Khazneh, Barát, Pokrovskiy and Szabó. No novelty is claimed for the ordinary Ramsey theorem, longest-path coloring, or the even-parity example. No broad normed-space Borsuk conjecture or arbitrary tree-product partition claim is made.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible schematic of the star top-label pattern and four-word parity family. The illustration encodes labels, not metric scale.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Run python3 build_reader.py (Pandoc and lxml), then python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. To reproduce deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
