# Exact verification of Halman's discrete line-direction Helly number

No external data, network access or floating-point geometric computation is required.

## Programs
1. Compile the exact author checker with `g++ -O3 -std=c++17 verify_halman_seven.cpp -o verify_halman_seven` and run `./verify_halman_seven`. Expected output: `options 25 for each omission; nodes 114522547; feasible 0`. It enumerates all necessary discrete configurations for the eight-member obstruction after the analytical reduction in Section 5.
2. Independently compile `g++ -O3 -std=c++17 independent_check.cpp -o independent_check` and run `./independent_check`. Expected output: `independent reverse-order DFS nodes 114522547 found 0`. This alternative uses a walk-based short-path predicate, reversed search order and compatibility filtering. Its result corroborates the exact absence of a full sequence.
3. Run `python3 verify_lower.py`. Expected output: `Lower bound PASS: seven disjoint closed squares, all four slopes fail, all seven deletions succeed`. All arithmetic in this script is exact rational arithmetic.

From the manuscript source folder the three files are in `code/`; in this standalone verification archive they are at the root. Run the above commands from the archive's extracted directory. The programs do not assess the historical classification theorem or the geometric reduction: these are presented and cited in the manuscript.

The two upper checkers were independently implemented, and the analytical argument checked through independent AI-based reviews. No human or Lean verification is claimed.
