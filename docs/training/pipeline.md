# How rounds use data

[EtaZero](../../README.md) · [简体中文](pipeline_CN.md)

## From games to updates

1. **Round 0** plays `bootstrap_games` to estimate yield. It contributes rows but consumes no training budget.
2. **Round 1** uses recent rows per game to estimate a top-up to `min-rows`. The first training allowance is one baseline budget.
3. **Later rounds** request roughly `train_steps × batch_size / replay_ratio` additional rows. The estimate uses the last two rounds and requests at least one game. Actual new rows earn credit at `replay_ratio` samples per row.
4. **Shuffle and train** operate on a fixed snapshot. Count complete batches per file, randomize file order and choose the prefix closest to the target. Ties favor fewer files. An empty prefix can be correct.
5. **Commit** subtracts actual consumed samples. The balance carries forward, including negative values. A round with updates completes one epoch.

## Example

At batch size 8, 32 samples buy four batches. If the first two shuffled files contain three and two full batches, either three or five batches is equally close. The shorter prefix trains on 24 samples and leaves 8 credits. This is why `train_steps` is a planning parameter. Compare runs using actual samples or committed time.

## Which model plays next?

The first trained model is accepted directly. Later candidates can enter a match against the accepted model when `gatekeeper_config` is set. Draws count half. For no result, White receives `(1 + noResultUtilityForWhite) / 2`. A rejection leaves the previous self-play model active while the learner keeps its updated optimizer and weights.

[Budget implementation](../../python/etazero/replay.py) · [Stage controller](../../python/etazero/run.py) · [Resume safely](checkpoints.md)
