# Choose the right model artifact

[EtaZero](../../README.md) · [简体中文](model-format_CN.md)

| Artifact | Consumer |
|---|---|
| `train/checkpoint.ckpt` | Learner recovery or `--weights` for a compatible new run |
| `models/<candidate>/model.bin` | Ordinary native inference. Direct model paths can also use `.bin.gz`. |
| `models/<candidate>/` with `model.json` | MuZero inference. Keep the three component files together. |
| `.onnx` | [ONNX Runtime](../ONNX_Model_Files.md) with matching graph metadata |

Resolve the current export from a run rather than sorting directories by name.

```bash
python - <<'PY'
import json
from pathlib import Path
root = Path("data/first-go")
model = json.loads((root / "state.json").read_text())["accepted_model"]
if model is None:
    raise SystemExit("No model accepted yet")
bundle = root / model
print(bundle if (bundle / "model.json").is_file() else bundle / "model.bin")
PY
```

## Diagnose a load failure

1. Verify the game, canvas and head layout. The result logits are W/D/L/NR. An upstream three-result network lacks the draw channel. Test fixtures in `cpp/tests/models` are not pretrained EtaZero agents.
2. Use `useMuZero=true` for a bundle with `representation.bin`, `dynamics.bin` and `prediction.bin`. The [exporter](../../python/export_muzero.py) writes `model.json` last. Keep the component roles, latent width, game and canvas consistent.
3. Match the native profile to the family. Search policy is a runtime choice. An ordinary model may use PUCT or Gumbel. A HumanSL secondary model must have the corresponding features and action layout.
4. Check `publish_weights` for ordinary versus SWA weights. [Restoring a learner](../training/checkpoints.md) requires its training directory, even when the published model is averaged.
