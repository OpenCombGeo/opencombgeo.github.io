# Illumination of signed matroid and real polymatroid independence bodies

Alexander Tolmachev, 30 December 2026.

The paper proves strict opposite-paired illumination and the equality classification for all loopless signed matroid independence bodies, along with the general ordinary equality theorem for normalized real half-density polymatroid bodies and the strict opposite-paired result in dimensions at least three. Low-dimensional strict paired results are prior. No result for all unconditional bodies or for all real polymatroids without half-density is claimed.

The proof is analytical with explicitly displayed finite integer comparisons. Reproduce these with Python 3:

```sh
python3 -B code/check-dense-inequalities.py
```

The expected output has positive gaps and PASS messages. The complete verification archive may be reproduced by `python3 -B make_verification.py`.

## Reproduce the author package

From the extracted archive use Tectonic with its standard packages available in a normal writable cache, Python 3, Matplotlib, lxml and Pandoc.

```sh
export MPLCONFIGDIR="$(mktemp -d)"
python -B make_figure.py
python -B make_verification.py
XDG_CACHE_HOME=/path/to/writable/tectonic-cache sh compile.sh
python -B build_reader.py
sha256sum -c SHA256SUMS.txt
```

The exact presentation sidecar build also uses the original pinned OpenCombGeo builder: build_integration.py takes its site tools directory and author_fixture.py takes the canonical 680-card local reference. Neither script publishes or changes the reference.

OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, https://opencombgeo.github.io/
