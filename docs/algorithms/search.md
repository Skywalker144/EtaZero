# Search and result values

[EtaZero](../../README.md) · [简体中文](search_CN.md)

## Selection and backup

In PUCT, an edge competes on the value of its continuation and a prior-weighted exploration bonus. The familiar term `P(a) × sqrt(N) / (1 + N(a))` explains why a plausible but lightly explored move can attract visits. The [selection code](../../cpp/search/search.cpp) also accounts for first-play urgency, exploration constants, child weights and concurrent work. A pending evaluation affects allocation without providing a completed value.

The evaluator can batch leaves from multiple search threads. A larger batch can improve throughput while delaying the return of values needed by other traversals. Benchmark thread count and batch size together on the intended board and model.

## Perspective

Let W, D, L and NR be white's win, draw, loss and no-result probabilities after conversion to the white perspective. The selection utility for white is

```text
U = winLossUtilityFactor × (W − L) + noResultUtilityForWhite × NR
```

A draw contributes zero. With W=0.5, D=0.2, L=0.3, NR=0 the reported `winrate` is 0.6 because it uses `(1 + W − L) / 2`. The actual win probability is 0.5. Always check `reportAnalysisWinratesAs` before comparing reports.

## Reuse

Ordinary PUCT can reuse a tree across moves and use graph search when configured. History, side to move and rules matter when merging positions. Gumbel starts a fresh tree. MuZero disables graph search because latent nodes have no real-board transposition identity. See [Gumbel](gumbel.md), [MuZero](muzero.md) and [benchmarks](../evaluation/benchmark.md).
