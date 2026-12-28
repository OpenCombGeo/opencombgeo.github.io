# The exact dimension threshold for unbounded clique matchings in diameter graphs

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The note determines the exact ambient dimension in which a diameter-one Euclidean set can contain arbitrarily many pairwise vertex-disjoint unit regular simplices of any given vertex count. It also gives the exact threshold for every prescribed sphere radius and uniform finite bounds below threshold. The proof compares normalized displacements of nearby labeled simplices and uses the classical orthoplex rank obstruction, then constructs a compact continuous family by rotating orthonormal frames in blocks of size two and three.

The result concerns clique matchings and transversals, not induced disjoint unions of clique graphs, the number of all cliques, chromatic deletion to fewer colors, or optimal finite matching bounds. Classical rank and orthogonal-subspace methods and earlier diameter-graph results are credited in the text.

Figure 1 plots the exact dimension formulas proved in the paper. Its generation script is not a search, a certificate or a dependency of the analytic proof.

## Reproduction and integration

The archive contains the manuscript (paper.tex and paper.pdf), style file, source and rendered figures, a catalogue card, a standalone citation, a native-MathML reader and source-exact integration sidecars. Generate the illustration and compile twice in an extracted folder using Python 3, Matplotlib, and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader requires Pandoc and lxml; it uses paper.aux from the second LaTeX run for equation and statement labels. The integration step uses the current public renderer and Notes extractor only to generate the two local sidecars. No scripts publish or deploy anything. SHA256SUMS.txt and release-manifest.json record integrity of the frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
