# 选择正确的模型文件

[中文首页](../../README_CN.md) · [English](model-format.md)

| 文件或目录 | 用途 |
|---|---|
| `train/checkpoint.ckpt` | 学习器恢复，或用 `--weights` 初始化匹配的新运行 |
| `models/<候选>/model.bin` | 普通网络原生推理。直接指定文件也可使用 `.bin.gz`。 |
| 带 `model.json` 的 `models/<候选>/` | MuZero 推理，三个组件必须放在一起 |
| `.onnx` | 元数据匹配的 [ONNX Runtime](../ONNX_Model_Files_CN.md) |

根据已接受模型指针定位导出，不要对目录名排序后猜测。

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

## 加载失败时逐项核对

1. 检查棋类、画布和输出头。结果顺序为 W/D/L/NR，上游三结果网络缺少独立和棋通道。`cpp/tests/models` 下是测试夹具，不能当作 EtaZero 预训练模型。
2. 对包含 `representation.bin`、`dynamics.bin` 和 `prediction.bin` 的目录使用 `useMuZero=true`。[导出器](../../python/export_muzero.py)最后写入 `model.json`。三个组件的角色、隐状态宽度、棋类和画布必须一致。
3. 原生配置应匹配网络族。搜索策略可在运行时选择，普通模型也可用 PUCT 或 Gumbel。HumanSL 次级模型须具备对应特征和动作布局。
4. 用 `publish_weights` 区分普通权重与 SWA 平均权重。发布平均权重时，[恢复学习器](../training/checkpoints_CN.md)仍需训练目录。
