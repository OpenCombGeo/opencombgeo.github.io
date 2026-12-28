# Normal quotients of antipodal families in fixed codimension

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The article proves a cardinality bound depending only on the maximum affine codimension, and reduces the compact antipodal simplex conjecture of Bárány, Makai, Martini and Soltan to finitely many ambient dimensions for every fixed codimension. In codimension three it proves the exact optimal common normal-space dimension of seven, attained by eight four-dimensional antipodal simplices. This is a linear quotient result, not a proof of the conjectured eight-member bound in codimension three. The paper also treats the mixed-codimension inequality in the subclass of polytopal hulls with antipodally symmetric simplicial normal fan. See the references for the earlier point, segment, codimension-two, cubical and subcube-coding methods.

## Reproduction

The LaTeX source is paper.tex, with the shared style opencombgeo-journal.sty. The complete compiled note is paper.pdf. The figure illustrates the binary decision tree; it is not a numerical experiment. The script make_figure.py generates both figure files using Python 3 and Matplotlib from the tree labels.

From an extracted archive, run:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The two LaTeX passes preserve paper.aux, used by the Pandoc/lxml reader generator to transfer statement, section and equation references. The integration step uses the current public OpenCombGeo shared renderer and Notes extractor; it writes only the two local sidecars. It does not publish or deploy anything. The files card.json, citation.bib, reader.css and index.html are the catalogue metadata, citation and native-MathML reader. SHA256SUMS.txt checks payload integrity.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
