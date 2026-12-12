# Train your first Go model

[EtaZero](../../README.md) · [简体中文](quickstart_CN.md)

After the [CUDA build](installation.md), start with the [7×7 check](../../configs/checks/source_go/run.cfg). It uses a small network and short games to exercise the pipeline. Use a fresh output path. Commands below reuse one directory deliberately.

## 1. Inspect the plan

```bash
bash scripts/run.sh check-config --config configs/checks/source_go
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 2 --dry-run
```

Look for `go`, `alphazero` and a canvas of 7. The second command also resolves paths and stopping limits. Neither starts games. Leave enough free GPU memory for the learner and model inference.

## 2. Run through iteration 2

```bash
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 2
python -m json.tool data/first-go/state.json
```

Iteration 0 collects bootstrap games with random evaluation. Iteration 1 tops up the data if necessary, shuffles it and schedules updates. A subsequent round can use the exported model. Check `completed_rounds`, `total_samples` and `accepted_model` separately. A completed collection round alone says nothing about learned weights.

For an interruption, read `active_round` and `phase`, then open the matching `rounds/NNNNNN/logs/` directory. Rerun the same command after resolving the cause. Increase the cumulative limit to continue beyond round 2. See [checkpoints](../training/checkpoints.md).

## 3. Inspect an accepted model

```bash
bash web/webui.sh --binary build/katago --models-dir data/first-go --config-dir configs/az_go
```

Choose the accepted export and board size **7**. This check uses a separate GTP profile for play. Compare two models with a [match](../evaluation/matches.md) under fixed conditions before drawing conclusions about strength. For a different game choose a [profile](../training/configuration.md) and a new run directory.
