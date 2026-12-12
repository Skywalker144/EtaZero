# Compare two models

[EtaZero](../../README.md) · [简体中文](matches_CN.md)

Choose [a match profile](../../configs/match) for the game. These files set rules, opening distribution and search settings. They do not choose players. For two ordinary Go networks compatible with 9×9, save this example as `configs/go_pair/match.cfg`. Replace both paths with immutable exports.

```ini
@include ../match/go.cfg
bSizes = 9
bSizeRelProbs = 1
allowRectangleProb = 0
numGameThreads = 1
numBots = 2
numGamesTotal = 20
botName0 = baseline
nnModelFile0 = /path/to/first/model.bin
botName1 = candidate
nnModelFile1 = /path/to/second/model.bin
```

```bash
bash scripts/run.sh match --config configs/go_pair/match.cfg --output-dir data/go-match --anchor baseline
bash scripts/run.sh match --output-dir data/go-match --fit-only --anchor baseline
```

## Before interpreting the result

- The example inherits a distribution of Go rules. Fix the rule options explicitly for a single-rule match. Review [common settings](../../configs/match/common.cfg) for visits, resignation, temperatures and concurrency. Twenty games illustrate the workflow and may have wide uncertainty.
- For a MuZero player, use the bundle directory and set the indexed `useMuZero1=true`, `useGraphSearch1=false`, `subtreeValueBiasFactor1=0` and `avoidRepeatedPatternUtility1=0` for bot 1. Choose the search rule independently. Gumbel needs [compatible settings](../algorithms/gumbel.md).
- Keep the same directory and inputs to resume. `results/plan.json` identifies the schedule. Each `results/game-N.json` stores a completed game. An interrupted game can restart with a different opening. Use a fresh directory if conditions change.
- Check `results/summary.json` by color and reason for termination before reading `elo.csv` and `elo.png`. See [Elo interpretation](elo.md).
