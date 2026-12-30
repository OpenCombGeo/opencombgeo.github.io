# Exact arithmetic audit

This supplement concerns the explicit method obstructions in Section 7 of *Comparing inscribed and circumscribed polygonal area errors*, Alexander Tolmachev, OpenCombGeo, December 30, 2026.

The general comparison is analytic. These finite computations verify the two exact displayed examples and test the gap identities on deterministic finite samples. They do not prove a universal comparison by random testing, and the two examples are not counterexamples to the unrestricted harmonic lower conjecture.

## How to reproduce

Requires Python 3 and only its standard library. Run from the extracted archive:

```sh
sha256sum -c SHA256SUMS.txt
python3 -B check_green_exact.py > replay.log
diff -u verification.log replay.log
```

The expected result is exit zero, all checksums correct and an empty difference. The checker uses `fractions.Fraction` for every rational calculation. The finite instances of the area kernels are generated with fixed random seed 13981, and all representative choices are enumerated in each test. The optimum inner partitions of the two explicit examples are checked by enumeration of every signed cyclic start and all internal cut pairs. Their outer areas are independently computed by determinant expansions over the cyclic direction gaps, not by using an assumed version of the target inequality.

The fixed-chart dodecagon has optimal quarter-deficit 69. The expected excess minus that deficit is 1803/280 for independent representative selection and 1959/560 for common quantile selection; some deterministic selection gives outer error 231/10. The central 18-gon has optimal quarter-deficit 1008. The three boundary-divider charts with weighted median selections (including ties) give minimum outer errors 5136/5, 470799/440 and 8117/8; another selection gives 525191/900. Those exact inequalities show failures of the respective choices only.

The archive contains this README, the checker, the expected stdout, and their SHA256 checksums. No proprietary solver, external data, or network access is required.
