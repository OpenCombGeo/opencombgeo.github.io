# Modular radix bounds for the metric dimension of Cartesian graph powers

[PDF](../../preprints/modular-radix-cartesian-metric-dimension.pdf) · [Read online](../../reading/modular-radix-cartesian-metric-dimension/index.html) · [Overview and history](../../notes/modular-radix-cartesian-metric-dimension/index.html)

Can one determine the asymptotic metric dimension of Cartesian powers even when no consecutive distance labeling exists? Yes. Modular labels give the exact leading coefficient for a 20-vertex partial cube and for its product with every complete graph. The original arithmetic-progression criterion fails even after multiplying this partial cube by any connected graph.

## Reproduce the article

Run python3 -B verify.py with assertions enabled. Compare its output to verification.log. The exact enumerations verify the modular scores and the absence of an interval labeling for the small example. They are finite calculations; the asymptotic argument and the product-stability result are proved in the manuscript. The seven-point modular example is attributed to Graham and Sloane. The scalar block rate does not assert existence of a general limit for metric dimension.

Run python3 -B make_figure.py with Matplotlib installed to regenerate the diagram in figures/ and the card preview. Run sh compile.sh with XDG_CACHE_HOME set to a populated Tectonic cache, or compile paper.tex with a compatible LaTeX installation and the included opencombgeo-journal.sty. After compilation use python3 -B build_reader.py (Pandoc and lxml) for the MathML text.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
