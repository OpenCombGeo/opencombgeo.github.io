# Reproducing the exact four-ball exclusion

This archive accompanies Alexander Tolmachev, *The maximum number of geometric permutations of congruent balls* (2026). It contains a complete procedural certificate, not a random test. No input data are required. The source generates all 256 sign charts and either proves every closed subdivision box incompatible with the necessary geometric conditions, or exits unsuccessfully. It never counts an unresolved box as excluded.

## Run

On a machine with a C++17 compiler supporting signed and unsigned 128-bit integers (GCC or Clang on x86-64 or AArch64), use

```sh
sha256sum -c SHA256SUMS.txt
g++ -std=c++17 -O3 verify.cpp -o verify
./verify > replay.txt
cmp exact-output.txt replay.txt
```

A successful full run exits with status zero and prints 256 chart records followed by

```
EXCLUDED 0 255 nodes 6010926 pin 228122 radial 420684 pair 2356785 depth 58
```

The six columns of each chart record are: its integer label, visited nodes, leaves rejected by pin orientation, leaves rejected by the homogeneous radial inequality, leaves rejected by pair separation or the triple-angle test, and maximum depth. There are exactly 3,005,591 rejected leaves. The number of nodes is twice the leaf count minus the 256 roots. The original source SHA-256 is `b2f976adc49f37402cdb8f276a707d01435d5c51259d598728acc1090aa876e9`; the full stdout SHA-256 is `3c7fff6496b7309b454b21f8d2b0f73183308c3a843e92a4b028485ec2d07343`.

The reference run with GCC 14.2.0 on Linux x86-64 took about 20 seconds on one core. A separately built full run with undefined-behavior checks finished in about 25 seconds with identical stdout. A recompilation for reproduction requires no network access, third-party numerical library or runtime data. Execution time depends on the processor and compiler flags.

For a separate overflow check, recompile with `-std=c++17 -O2 -fsanitize=undefined -fno-sanitize-recover=all` in place of `-std=c++17 -O3` and repeat the two final commands. A subset may be audited, for example `./verify 216 216`: both arguments are inclusive chart labels. Subset totals do not certify the other charts.

## Relating the source to the proof

* `I`, `floorq`, `ceilq`, `floorroot` and `ceilroot` enclose real expressions using integer endpoints divided by 2^32. Products use all four endpoint pairs; quotients require a positive interval; the Newton integer square-root loop starts with a power of two bounding the root from above. No floating-point instructions or compiler rounding-mode assumptions are used in these operations.
* `arc` maps an interval of half-angle parameters into the signed transverse coordinate. Its only interior extremum is at one half.
* `pin` tests all six determinants of the four signed normals, allowing either common orientation. For an undecided determinant it imposes no constraint.
* In successive two-bit chunks from least significant to most significant, the chart number gives the signs for A, B, C and D; the low bit controls u, the high bit controls v, and 1 means positive. The two line orders in `O` are ABCD and ACDB.
* `radial` acts only on chart 216. It uses the four explicitly rationalized pair inequalities in the paper. It declines to reject a box if the hypotheses on its denominators are not verified. The final cross multiplication never divides by either the inter-axis distance or the cosine.
* `rule` calls the pin and radial tests and then checks each of the six ball pairs in both orders. `pos2` stores the positions of A, B, C and D in the second order.
* `walk` bisects the widest weighted coordinate in lattice ticks. Both children contain their shared endpoint. Failure to refine an undecided box raises an exception. All 256 root boxes are generated in `main`.

As a sensitivity check, an independent replay at scale 2^36 with weights (12,14,16,17,18,19) also excluded all 256 charts: 5,034,070 nodes; 201,489 pin leaves, 438,724 radial leaves, 1,876,950 pair leaves; maximum depth 58. These optional choices produce different counts and are not needed to reproduce the pinned certificate.

Figure 1 of the paper is explanatory and has no role in the interval computation.
