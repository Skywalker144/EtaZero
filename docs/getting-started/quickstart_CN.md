# 训练第一个围棋模型

[中文首页](../../README_CN.md) · [English](quickstart.md)

完成 [CUDA 构建](installation_CN.md)后，从[七路围棋样例](../../configs/checks/source_go/run.cfg)开始。它使用小网络和短对局检查训练流程。首次运行请选择新目录，以下命令有意复用同一目录。

## 1. 核对配置

```bash
bash scripts/run.sh check-config --config configs/checks/source_go
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 2 --dry-run
```

检查棋类 `go`、算法 `alphazero` 和画布大小 7。第二条命令还会显示目录和停止条件。两条命令均不启动对局。训练前为学习器和模型推理留出显存。

## 2. 执行到第 2 轮

```bash
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 2
python -m json.tool data/first-go/state.json
```

第 0 轮用随机评估采集冷启动对局。第 1 轮按需补齐数据、洗牌并安排更新。后续轮次可使用导出的模型。分别核对 `completed_rounds`、`total_samples` 和 `accepted_model`。只有采集完成记录时还无法判断是否已有训练权重。

若中断，先查 `active_round` 和 `phase`，再查看对应的 `rounds/NNNNNN/logs/`。解决原因后重跑相同命令。要在第 2 轮之后继续，提高累计轮次上限即可。详见[检查点与恢复](../training/checkpoints_CN.md)。

## 3. 打开已接受模型

```bash
bash web/webui.sh --binary build/katago --models-dir data/first-go --config-dir configs/az_go
```

选择已接受的导出模型和 **7 路**棋盘。样例对弈使用独立的 GTP 配置。判断强弱需固定条件进行[比赛](../evaluation/matches_CN.md)。想训练其他棋类时，另选[配置目录](../training/configuration_CN.md)和新的输出目录。
