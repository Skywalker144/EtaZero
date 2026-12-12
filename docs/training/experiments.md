# Schedule multiple runs

[EtaZero](../../README.md) · [简体中文](experiments_CN.md)

An experiment assigns independent runs to GPU slots. Inspect the supplied [example](../../configs/autoexp_example/exp.cfg) without launching jobs.

```bash
bash scripts/autoexp.sh --config-dir configs/autoexp_example --work-dir data/comparison --dry-run
```

Automatic Elo requires all arms to use the same game. If you tried the [Renju override](../games/gomoku.md), move that local override out of the example profile before comparing Freestyle runs. Check the match rules too.

## Write an experiment

For two Go profiles, save this as `configs/go_pair/exp.cfg`. Choose your own budget. Omit `gpus` to run serially. To use two visible devices, set `gpus = 0,1` under `[experiment]` in `exp.cfg.local`.

```ini
[experiment]
iterations = 2
shared_init = true

[arms]
puct = ../az_go
gumbel = ../gaz_go
```

```bash
bash scripts/autoexp.sh --config-dir configs/go_pair --work-dir data/go-pair --dry-run
bash scripts/autoexp.sh --config-dir configs/go_pair --work-dir data/go-pair
```

## Interpret the plan

One learner uses one device. Each slot runs one arm at a time. The budget applies to each arm. With `shared_init=true`, compatible arms share a zero-sample initialization grouped by game, canvas and network. Optimizer state and generated games remain independent. Review resolved profiles for other differences before attributing effects to search.

Inspect `plan.json`, `status.json` and `runs/<arm>/state.json`. If one arm fails, scheduling stops and running arms receive a stop request. Retry with the same work directory. An optional `[evaluation]` section schedules [incremental Elo](../evaluation/elo.md) after training. A failed evaluation can be retried without repeating completed runs.
