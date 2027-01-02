# Minimal positive k-spanning configurations and unneighborly polytopes

Alexander Tolmachev, 2 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/minimal-positive-spanning-unneighborly-polytopes.pdf) · [Read online](../../reading/minimal-positive-spanning-unneighborly-polytopes/index.html) · [Overview](../../notes/minimal-positive-spanning-unneighborly-polytopes/index.html)

How many vectors can be indispensable if the configuration must positively span after any $k-1$ deletions? For $k=2$ the maximum in rank $r\ge1$ is $\max\{4r,\lfloor(r+2)^2/4\rfloor\}$. By Gale duality the unrestricted minimum number of vertices of an unneighborly polytope in dimension $d\ge2$ is $\min\{\lceil4(d+1)/3\rceil,d+1+\lceil2\sqrt d\rceil\}$. These answer the two-fold questions of Marcus discussed by Wotzlaw and Ziegler. Mani’s illumination theorem and examples already give the simplicial minimum in this case.

For $k=3$ the maximum in every positive rank is $\max\{6r,m+(r+2-m)\binom{m}{2}\}$ with $m=\lceil2(r+2)/3\rceil$. The proof uses external set-pair estimates and exact computation. For $d\ge4$ the unrestricted vertex minimum is $d+1$ plus the least positive rank at which this maximum reaches $d+r+1$. The simplicial minimum follows the same rule with $6r$ replaced by $3(r+1)$. The minima agree for $d\ge25$. The [verification archive](../../verification/minimal-positive-spanning-unneighborly-polytopes.zip) and [instructions](VERIFICATION-README.md) cover the scalar inequalities and finite graph searches, not the geometric reduction or the external theorems.

For $r\ge4$ and $k\ge2$, the maximum configuration size, the largest size of a minimal affine $k$-fold halfspace cover in dimension $r-1$ and the Helly number with tolerance $k-1$ in that dimension are all within absolute constant factors of $\binom{r+k-2}{k}$. Their common leading coefficient at fixed $k$ is $c_k=(k-1)^{k-1}/(k^k(k-1)!)$. This sharpens Wotzlaw’s bounds. These estimates do not require Bai’s results.

Using Bai’s external exact and weighted set-pair bounds, the paper identifies all three maxima for $k\ge3$ and $r\ge10^6 k^2 k!\,k^k$. With $m=\lceil(k-1)(r+k-1)/k\rceil$, their value is

$$F_k(r)=m+\binom{m}{k-1}(r+k-1-m).$$

For each fixed $k\ge3$ and sufficiently large $d$, the minimum vertex counts of unrestricted and simplicial $k$-unneighborly polytopes coincide. Both equal $d+1$ plus the least positive rank $r$ with $F_k(r)\ge d+r+1$, using the maximization definition of $F_k$ for arbitrary rank. For tolerance two the exact Helly number is obtained in every positive dimension; the planar value ten is due to Jobson, Kézdy and Lehel. Bai’s cited Lean statements are external inputs, not independently rebuilt proofs. Figure 1 illustrates the planar reduction to halfplanes.

The uniform upper bound refines [Helly numbers with tolerance and transversals of maximum faces](https://opencombgeo.github.io/preprints/tolerant-helly-maximum-face-transversals.pdf) in [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

## Reproduction

To replay the three-fold checks, use Python 3.8 or later with assertions enabled and GNU g++ with libstdc++ supporting C++17 and 32-bit int. The following command runs the checks and rebuilds the standalone archive from the paper directory. Start with a clean copy without verification.zip. If working from the complete source package, first move verification.zip out of the directory, then compare the rebuilt file with the original.

    python3 -I -B build_verification.py

Use this paper directory in the public checkout to regenerate the figure, PDF and MathML reader. The build used Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8 (DejaVu Sans), lxml 6.1.1, Pillow 13.0.0, Pandoc 3.1.11.1 and Tectonic 0.17.0. Set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle (its SHA256SUM file contains `088715c8a9f6f6e4b7c1ff00d43949d9966cf1d9e31c4ef1b334789b53e3ef11`) and XDG_CACHE_HOME to an empty writable cache directory. In a clean copy of this directory run:

    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The compilation script runs Tectonic twice with a fixed timestamp. Retain paper.aux for the reader. For the presentation data, set SITE to the absolute path of a clean OpenCombGeo/opencombgeo.github.io export of commit bb69cfdc0408130bcb7609dba7e1a46b0301f00e (without .git). Run:

    python3 -B build_integration.py "$SITE/tools"

Only the complete source package contains the additional preview and archive tools. When reproducing that package, work in a freshly extracted directory with the original ZIP outside it. Run the steps above and then the following commands. Set COMPANION to the absolute path of the companion PDF linked above (SHA-256 `6088be2ef3aefc1e24b9abf28ba80ce6a5c0fe0adc8e0f469b6604f122b9dc9b`). The reference checkout predates that paper.

    python3 -B author_fixture.py "$SITE" --companion "$COMPANION"
    sha256sum -c SHA256SUMS.txt
    python3 -B freeze_package.py

Compare the regenerated ZIP with the original. Byte identity depends on matching tools, fonts, bundle, cache and compression libraries.
