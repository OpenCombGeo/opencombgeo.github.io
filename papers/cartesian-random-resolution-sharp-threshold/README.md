# Sharp thresholds for random resolution of Cartesian powers

[PDF](../../preprints/cartesian-random-resolution-sharp-threshold.pdf) · [Read online](../../reading/cartesian-random-resolution-sharp-threshold/index.html) · [Overview and history](../../notes/cartesian-random-resolution-sharp-threshold/index.html)

How many independent random landmarks are needed to distinguish every point of a high Cartesian power of a fixed finite metric space? For a connected graph with at least two vertices, the sharp coefficient of n/log n is 2 log K, where K counts distinct distance-row differences. For a finite real metric, an exact projection-entropy formula replaces log K. The result also determines the limiting minimum relative Hamming separation and gives the same leading term for the three probabilistic metric dimensions of Cartesian graph powers.

## What is verified

The article proves asymptotic statements analytically for fixed alphabets and fixed full-support sampling laws, using exact answers. For the random threshold the landmark coordinates and trials are independent with a common distribution. No simulation is used to infer a threshold. The separation theorem counts changes to entire answers, not small perturbations of their numerical values. The optimal separation section permits arbitrary laws and establishes a universal limiting ceiling, a fractional metric dimension limit and an exact star-power result. It does not determine the smallest deterministic list size at a given target separation.

Run python3 -B verify.py with assertions enabled. It checks row-difference counts for paths and complete graphs with 2 to 12 vertices, computes Hamming separation caps using rational arithmetic, and checks tree-cut projections, product metrics at two scales and the vertex/edge row distinctions for small paths and complete graphs. Expected output:

PASS: path/Hamming alphabets, exact separation caps, independent tree/product encodings, mixed graph row distinctions

## Building

From the source directory, run python3 -B make_figure.py (Matplotlib) to draw the two uniform Hamming curves from the limiting formula. Run sh compile.sh with XDG_CACHE_HOME set to a populated Tectonic cache, then python3 -B build_reader.py with Pandoc and lxml installed to generate the MathML text.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
