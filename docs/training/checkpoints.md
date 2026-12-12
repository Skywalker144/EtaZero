# Resume, initialize or play

[EtaZero](../../README.md) · [简体中文](checkpoints_CN.md)

| Goal | Input | State carried over |
|---|---|---|
| Continue training | Same run directory and matching configuration | Committed stages, learner checkpoint, replay accounting and available shards |
| Start another run | New directory and `--weights` pointing at a compatible checkpoint | Ordinary weights and model buffers |
| Play or analyze | [Model export](../reference/model-format.md) and native profile | Inference weights |

## Resume

After a graceful stop, repeat the original command without `--weights`. The iteration limit is cumulative. For example, continuing a run that completed 2 through round 4 schedules at most two more rounds.

```bash
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 4
```

The learner restores the saved model, optimizer, clocks, applicable averaging, random state, gradient scaler and reader cursor. In-flight games, unflushed rows, search trees, fork queues and game RNG streams are lost on process exit. A restart need not reproduce identical games.

## Locate progress

- `config.json`, `source.json` and `source.tar.gz` capture the run inputs. Preserve the directory and original paths. A stage can refer to absolute files.
- `state.json` tracks the active phase. `rounds/NNNNNN/commit.json` records a finished round before the top-level pointer advances.
- `selfplay/` holds raw games and `shuffleddata/` holds training snapshots. Partial shuffle directories are rebuilt. The controller retains the two most recent committed snapshots and the active one.
- `train/checkpoint.ckpt` determines learner recovery. `models/` holds immutable candidates. Follow `accepted_model` rather than timestamps.

Use Ctrl+C and wait for the child processes to exit. Keep the run lock intact. A saved gatekeeper decision is reused. An incomplete match without a decision is retried separately.

## Initialize independent training

```bash
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/second-go \
  --weights "$PWD/data/first-go/train/checkpoint.ckpt" --iterations 2
```

The new run stores its own copy under `initial/`. It initializes optimizer, averages and counters independently. Use a trusted checkpoint with the same network configuration.
