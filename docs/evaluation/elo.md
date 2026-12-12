# Elo and model selection

[EtaZero](../../README.md) · [简体中文](elo_CN.md)

Use `match` for explicit participants, `arena` for a schedule over training history and `autoelo` when you plan to extend comparisons and reuse completed pair games. Point discovery at runs for the same game. Preview the actual pairings before consuming GPU time.

```bash
bash scripts/run.sh arena --data data/go-pair/runs --config configs/match/go.cfg \
  --output-dir data/go-arena --stride 2 --neighbors 1 --games-per-pair 20 --dry-run
bash scripts/autoelo.sh --data data/go-pair/runs --config configs/match/go.cfg \
  --output-dir data/go-elo --sample-seconds 3600 --final-cross --dry-run
```

## Selection and reuse

Remove `--dry-run` to play. A model enters the history when first accepted. Rejections and continued use of an existing model do not add players. `--sample-seconds` chooses the nearest available checkpoint at covered time marks, preferring the earlier round on a tie. The plotted point uses its actual time. Incomplete or invalid timing rules out a time comparison.

`--neighbors` connects nearby models within each run. `--final-cross` adds comparisons between the final selections of different runs. Ensure the comparison graph is connected. Reusing the same compatible pair with a larger requested count in `autoelo` appends the missing games. Refit a completed session with `bash scripts/autoelo.sh --output-dir data/go-elo/latest --fit-only`.

## Read the scale

- `--anchor` sets relative zero. `stderr` describes uncertainty in a difference from that anchor. Its own zero error follows from the definition.
- Draws and no-results each contribute half a point to Elo. Raw results retain separate categories. `--prior-games` controls regularization and `--first-player-advantage` fits a first-player term.
- Equal visits can cost different amounts of time. Report devices, inference precision, budgets, game counts and the actual training times sampled. Repeated matches of one checkpoint do not measure variation across training seeds.
