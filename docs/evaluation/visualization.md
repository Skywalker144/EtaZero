# Read training curves

[EtaZero](../../README.md) · [简体中文](visualization_CN.md)

Use `auto_plot=true` in `run.cfg` for updates after round commits. To rebuild figures from stored observations without loading a model, choose an output directory.

```bash
bash scripts/run.sh plot --run-dir data/first-go --output-dir data/first-go-figures
```

| Figure | Question |
|---|---|
| `training.png` | How do outcomes, effective sample counts and training signals change? |
| `loss.png` | Which supervised terms account for a change in loss? |
| `logs/performance.png` | Is time going to self-play, data preparation or updates? |

Compare the same horizontal axis. Generated rows, consumed samples and elapsed time advance differently. The controller tracks committed wall time with measured learner compilation removed. If timing is invalid, do not reconstruct elapsed time from file dates.

[Plotting](../../python/etazero/plotting.py) reads [observations](../../python/etazero/observations.py) from stage logs, learner metrics and committed counters. Missing observations remain gaps. Standard synchronous runs do not prepare a validation split. A missing validation curve is expected. MuZero forward losses and backward gradient multipliers differ. A smooth training loss alone cannot establish strength.
