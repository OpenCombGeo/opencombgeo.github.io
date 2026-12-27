# Prescribed two-distance circumradii on trees

Every rational squared circumradius above one half is realized in minimum dimension by a tree of diameter at most six; no tree attains one half. A separate planar bipartite construction with vertex-cover number at most seven includes the endpoint. The paper also distinguishes the limiting lower squared radius of bounded-degree trees from that of bounded-degree connected graphs. It does not characterize irrational values or optimize the size of a tree realizing an individual value.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib to render the PDF figure and its PNG preview. The drawing shows all 49 vertices and all 48 edges of the example of squared circumradius two.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and the PDF figure beside the source.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. It takes the source, LaTeX cross-reference numbers, and card metadata and produces the HTML reader with native MathML and the citation file. The site supplies its shared typography and reader script.
4. The optional verification archive contains `verify_tree.py`, reference output and a separate README with exact commands. The checker uses only Python's standard library. The main proofs are analytic.

The two integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.

