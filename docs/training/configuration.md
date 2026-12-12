# Configure one run

[EtaZero](../../README.md) · [简体中文](configuration_CN.md)

Select one directory under [configs](../../configs). Prefixes `az`, `gaz`, `mz` and `gmz` select AlphaZero, Gumbel AlphaZero, MuZero and Gumbel MuZero respectively. Suffixes `go`, `gomoku`, `hex` and `xiangqi` select the game. The `checks` profiles are small integration examples with separate native files.

| File | What to change |
|---|---|
| `env.cfg` | Game, canvas, board distribution, rules and komi |
| `net.cfg` | Trunk, model family parameters and MuZero unroll |
| `selfplay.cfg` | Algorithm, search, opening, parallel games and inference |
| `shuffle.cfg` | Replay window, minimum rows, shard size and workers |
| `train.cfg` | Batch size, optimizer, learning rate, precision and averaging |
| `run.cfg` | Round budgets, publication, gatekeeper and plotting |
| `gtp.cfg` | Separate native settings for Web and interactive play |

## Make a local override

Read `@include` relative to its containing file. Later values override included values. Each sectioned file can have a sibling `.local` overlay read after that file. Put the following in `configs/az_go/run.cfg.local` to change only that profile. A local override on a shared baseline affects its consumers.

```ini
[run]
publish_weights = ordinary
auto_plot = false
```

```bash
bash scripts/run.sh check-config --config configs/az_go
bash scripts/run.sh run --config configs/az_go --iterations 2 --dry-run
```

Use lowercase `true` or `false`. Define a key once per file and section. Some search sections share the same key space. The [translator](../../python/etazero/translation.py) applies the environment last. Inspect the resolved values before running. Native GTP and match files use flat keys, with their own includes and no automatic `.local` override. Do not feed sectioned training files directly to the engine.

For a reusable variant, create a sibling directory and include the matching file from the base profile in each file. Keep local paths out of shared profiles. See [experiments](experiments.md).
