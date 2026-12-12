# What each position teaches

[EtaZero](../../README.md) · [简体中文](training-targets_CN.md)

A training row carries features, targets and weights. A zero weight suppresses a term even when its storage is present. Inspect the [writer](../../cpp/dataio/trainingwrite.cpp) alongside [loss computation](../../python/katago/train/metrics_pytorch.py).

| Signal | Interpretation |
|---|---|
| Policy | Search distribution over the action domain. Gumbel can assign mass to unvisited moves. |
| Q | Supervision on searched actions. An unvisited action has no measured return. |
| Result | Win, draw, loss and no result in W/D/L/NR order. Draw and no result have separate labels. |
| TD | Three horizons combine subsequent search values and the available boundary value. |
| Future position | Spatial supervision at 8 and 32 moves when available. |
| Auxiliary estimates | Variance time and short-term value error help estimate search uncertainty. |

A completed draw has target `[0,1,0,0]`. A Go no-result has `[0,0,0,1]`. Non-Go games mask NR. Their training games can stop at a move cap. If the position is still live, the final estimate supplies a TD boundary, the main terminal label is masked and unavailable future positions receive zero weight. Do not count a cutoff as a draw.

MuZero retains intermediate trajectory positions even if they were not sampled as independent roots. The [unroll mask](muzero.md) describes real transitions. Per-head weights describe available supervision. Inspect [loss curves](../evaluation/visualization.md) with both distinctions in mind.
