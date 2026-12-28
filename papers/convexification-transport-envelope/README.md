# Sharp transport bounds for diameter partitions of convex hulls

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The manuscript gives a sharp universal envelope for the optimum diameter of pieces of a closed convex hull, given a matrix of diameters and cross distances for a cover of its generators. It is the corresponding simplex covering functional in a finite transportation cost, including identical pairs when the transport diagonal is positive. For every compatible matrix, finite-dimensional normed-simplex examples approach the bound. The supremum over dimensions and norms is not a fixed-dimension attainment assertion.

In the uniform diameter-one case, the exact supremum for the optimum output diameter is d+(1−d)τ, where d is the optimum input k-piece diameter and τ is the output-piece optimum for the k-coordinate probability simplex in total variation. Finite-dimensional taxicab examples suffice. With the same number k of input and output pieces the value is attained and is 1−(1−d)/k. We explicitly credit the previously published total-variation simplex formula; the new result is the sharp convexification transfer.

The proof is analytical: grouped convex coefficients give the transport upper bound, finite nets and replicated simplex vertices in the Arens–Eells space give sharpness, and a product of simplices yields the uniform case. An exact finite linear-programming description is included as a standard algorithmic corollary; the analogous facet-selection and dual-vertex method of Liu, He and Wu (2026) is credited. No efficiency claim or nonpolyhedral rationality claim is made. The figure illustrates the transport and replica steps and provides no computational evidence.

## Contents and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled seven-page manuscript.
- `make_figure.py`, `figure-1.png`: reproducible schematic and preview.
- `index.html`, `reader.css`, `build_reader.py`: full reading edition with native MathML and generator.
- `card.json`, `citation.bib`: collection card metadata and citation.
- `integration/`, `build_integration.py`: literal math spans and exact reader-derived Notes excerpts.
- `release-manifest.json`, `SHA256SUMS.txt`: release metadata and payload hashes.

First verify the distributed files with `sha256sum -c SHA256SUMS.txt`. From the extracted directory, using Python 3, Matplotlib, lxml, Pandoc and standard TeX Live (including Latin Modern, AMS, hyperref, geometry, microtype and graphics packages), rebuild as follows:

```sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
python3 build_integration.py /path/to/compatible/OpenCombGeo/site/tools
```

The manuscript and illustration are self-contained; the reading edition uses shared site assets. The integration generator additionally needs the canonical collection tools from a compatible site checkout, supplied as its command-line argument. PDF metadata and compression can differ with the TeX distribution. The archive does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
