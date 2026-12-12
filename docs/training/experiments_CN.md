# 调度多组训练

[中文首页](../../README_CN.md) · [English](experiments.md)

实验调度器把独立训练分配给不同 GPU 槽位。先检查[示例配置](../../configs/autoexp_example/exp.cfg)生成的计划，以下命令不会启动任务。

```bash
bash scripts/autoexp.sh --config-dir configs/autoexp_example --work-dir data/comparison --dry-run
```

自动 Elo 要求各组的 `game` 相同。如果试过[连珠配置](../games/gomoku_CN.md)，在运行自由五子棋对照示例前，请先把该组的 `env.cfg.local` 移出配置目录，并核对比赛棋规。

## 新建实验

以两组围棋配置为例，将下列内容保存到 `configs/go_pair/exp.cfg`，按需调整预算。省略 `gpus` 时串行运行。若要使用两张可见设备，在 `exp.cfg.local` 的 `[experiment]` 中设置 `gpus = 0,1`。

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

## 解读计划

一个学习器使用一张设备，每个槽位同时只运行一组训练。预算分别适用于各组。`shared_init=true` 时按棋类、画布、网络配置分组，共享匹配的零样本初始化。优化器状态和生成的棋局相互独立。比较搜索算法前需核对解析后的配置是否还有其他差异。

查看 `plan.json`、`status.json` 和 `runs/<组名>/state.json`。任一组失败会暂停队列并通知运行中的其他组停止。重试时沿用工作目录。可选的 `[evaluation]` 在训练结束后安排[增量 Elo 评估](../evaluation/elo_CN.md)。评估失败时可重试，无需重复已完成的训练。
