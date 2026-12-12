# Python components · Python 模块

[First run](../docs/getting-started/quickstart.md) · [首次训练](../docs/getting-started/quickstart_CN.md) · [Recovery](../docs/training/checkpoints.md) · [恢复](../docs/training/checkpoints_CN.md)

| Task / 任务 | Code / 代码 |
|---|---|
| CLI and profiles / 命令与配置 | [CLI](etazero/__main__.py) · [profiles](etazero/profiles.py) · [translation](etazero/translation.py) |
| Round accounting / 轮次与额度 | [controller](etazero/run.py) · [replay](etazero/replay.py) |
| Training data / 训练数据 | [shuffle](shuffle.py) · [MuZero trajectories](katago/train/muzero_data.py) |
| Model and loss / 网络与损失 | [learner](train.py) · [layers](katago/train/model_pytorch.py) · [metrics](katago/train/metrics_pytorch.py) |
| Export / 导出 | [ordinary](export_model_pytorch.py) · [MuZero](export_muzero.py) |
| Experiments / 实验 | [scheduler](etazero/experiment.py) · [evaluation](etazero/evaluation.py) · [Elo](etazero/autoelo.py) |
| Interactive play / 交互对弈 | [catalog](etazero/web_catalog.py) · [session](etazero/web_session.py) · [transport](etazero/gtp.py) |

Use the root [launcher](../scripts/run.sh) for synchronized training. Standalone helpers under [selfplay](selfplay) expect their own file layout and do not manage the controller's round state.

同步训练从仓库根目录的[启动脚本](../scripts/run.sh)进入。[selfplay](selfplay) 里的独立脚本有自己的文件布局，不负责控制器的轮次恢复。
