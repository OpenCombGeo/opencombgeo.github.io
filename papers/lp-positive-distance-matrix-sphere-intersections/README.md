# Regular distance coordinates for sphere intersections in Lₚ subspaces

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Let X be a d-dimensional real subspace of Lp, with 2<p≤4, let c_1,...,c_m be distinct centers, and write D for their matrix of powered distances. For prescribed powered radii b, the condition M(b)=b1ᵀ+1bᵀ−D positive definite forces affine independence of the centers. If m≤d, the common sphere intersection is a compact C² manifold diffeomorphic by normalized quotient projection to the sphere of dimension d−m. If m=d it has exactly two points, and if m>d the intersection is empty. The simultaneous map of powered distances and quotient direction gives a global reconstruction on the open convex positive-definite region. A scalar form of the criterion for common radii is also given.

The new scope is three or more centers with arbitrary unequal data in the definite region. The two-sphere radial projection in strictly convex spaces is classical (Väisälä, Lemma 2.2); local two-center transversality likewise follows from smoothness and strict convexity. The conditional-positive kernel and additive matrix representations are classical. No claim is made for arbitrary data outside the definite region, general norms, equilateral cardinality or simplex completion.

## Reproduction

The LaTeX source is paper.tex, the style is opencombgeo-journal.sty, and the compiled seven-page note is paper.pdf. The proof is mathematical: no numerical search or solver certificate is required. The figure illustrates the positive-definite data section and quotient curve for the exact example of three centers 0,e_1,e_2 in ℓ₃⁴. Its derivation and the exact matrix determinants are in the manuscript. The supplied script make_figure.py generates the PDF and PNG; the figure is illustrative, not a proof of the theorem.

From an extracted archive, with Python 3, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader generator transfers the equation, statement and section references from paper.aux into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. It does not publish or deploy anything. The card.json, citation.bib, reader.css and index.html files provide the catalogue metadata, citation, and standalone native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
