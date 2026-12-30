# Optional finite diagnostic

The accompanying C++17 evaluator plays the exact empty-board integer square game for meshes 2 through 9 and the displayed necessary budgets for the conjectured continuous capacity 1/2. A winning output means that budget can be packed online with integer coordinates; it does not prove the real-input conjecture. The analytic approximation theorem is independent of these finite computations.

Compile with GCC or Clang on a platform supporting unsigned 128-bit integers:

```sh
g++ -O3 -std=c++17 grid_game.cpp -o grid_game
./grid_game 9 180
```

The second argument is a wall-clock limit, in seconds, per mesh. Increase it if a slower computer returns UNKNOWN. UNKNOWN means the computation was not completed; it is not LOSS. Columns are mesh, total volume budget in unit cells, outcome, and evaluated recursive states. Compare the resulting eight lines to `grid-game-expected.txt`. The time limit is the only non-mathematical termination condition. No floating-point geometric comparisons are used: legal placements and all intersections are represented by integer cell masks, and board symmetries only identify equivalent states. A verified winning empty smaller board can be used as a safe continuation when it fits in vacant cells. The residual unit-only case is immediate.
