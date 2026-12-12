# Self-play and starting positions

[EtaZero](../../README.md) · [简体中文](selfplay_CN.md)

The controller fixes one model for the entire round and calls [the game runner](../../cpp/program/play.cpp). The native writer records games and training rows. The number of positions kept per game depends on filtering, forks and side searches. Read the row count directly.

## Three ways to begin

- **Empty board** — The rules and board distribution come from `env.cfg`. Bootstrapping without weights uses a random evaluator.
- **Opening prefix** — [Balanced openings](../../cpp/program/balancedopening.cpp) run before policy initialization. Their moves establish the history. They do not supply search policy targets.
- **Recorded position** — Import a game or a hint with the correct game identity and history. A terminal position cannot start self-play. See [records](../evaluation/records.md).

## Controlling the prefix

`balanceOpeningProb` governs the chance of attempting a balanced opening. Gomoku proposes a random skeleton, rejects terminal starts and scores legal candidate moves. A candidate with next-player value `v = W − L` has weight `(1 − v²)^balanceOpeningDropPow`. Raising the exponent concentrates mass near even positions.

Hex samples templates, random fills and first-move rejection in order. These probabilities are conditional. If policy initialization is enabled, existing moves shorten the sampled extension. With exponential sample `x`, configured mean `m` and existing move count `n`, Gomoku uses `floor(xm − 2n)` and Hex uses `floor(x(m − 2n))`, both clamped at zero.

## What reaches the learner

The learner sees a shuffled snapshot. MuZero keeps trajectory context for future steps. Search on a side position cannot supply subsequent moves from the main game. See [targets](../algorithms/training-targets.md) and [round accounting](pipeline.md).
