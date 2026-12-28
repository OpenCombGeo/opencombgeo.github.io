# The leading diameter deficit for partitions of ℓₚ unit balls

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

For every fixed finite 1<p<∞, the optimum largest piece diameter divided by two for a partition of the unit ball of ℓₚⁿ into n+1 pieces is 1−C(p)/(pn)+o(1/n). The constant C(p)=supₘ m eₚ(m) uses the optimum common additive energy in covers of unit spheres by m antipodal pairs of sets. It is positive, finite, continuous and nondecreasing. The ball and sphere optima coincide for all sufficiently large n. This extends the prior Euclidean result and repeated-block method of Cinna Davis and OpenAI Codex; it does not evaluate C(p), claim a new Euclidean result, or concern arbitrary bounded sets in ℓₚⁿ. No uniformity at p=1 or p=∞ is claimed.

The proof is analytical. A scalar signed-power comparison transfers an additive diameter-deficit energy to Euclidean Mazur coordinates, an unequal-radius inequality permits suspension and block scaling, and q repeated blocks plus the remaining singleton blocks are covered by n positive classes and one residual class. The figure illustrates the block structure; it provides no computational evidence.

## Contents and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled five-page manuscript.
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
