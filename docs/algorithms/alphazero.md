# AlphaZero

[EtaZero](../../README.md) · [简体中文](alphazero_CN.md)

An agent plays both colors with the same fixed network. At each training position the network proposes a policy and estimates the result. Search uses the rules engine to play hypothetical moves, evaluates leaf positions and returns a stronger policy target. After the game the writer attaches result targets to the retained positions.

## One position, three distributions

- **Prior** — Network logits after masking illegal actions and applying policy settings.
- **Training target** — Search allocates visits to root edges. PUCT derives targets from search counts with the configured pruning and processing. A [Gumbel root](gumbel.md) uses a dense improved policy.
- **Played move** — Temperature, selection mode and the current move number can change the move sampled for the game. The learner receives a distribution even when only one move is played.

Consider two legal actions with prior probabilities 0.8 and 0.2. If search finishes with 12 and 28 visits, the normalized counts are 0.3 and 0.7 before any target adjustments. The writer can supervise both actions even if the game continues with the second.

## Inspect a run

Start with [the Go profile](../../configs/az_go) or [Gomoku](../../configs/az_gomoku). Check the resolved game, canvas, search algorithm, visit limits and model kind together. Training budgets and GTP settings are independent.

```bash
bash scripts/run.sh run --config configs/az_gomoku --iterations 2 --dry-run
```

[Search](search.md) · [Training targets](training-targets.md) · [Self-play](../training/selfplay.md)
