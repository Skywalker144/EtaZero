# 续训、初始化与对弈

[中文首页](../../README_CN.md) · [English](checkpoints.md)

| 目标 | 输入 | 沿用内容 |
|---|---|---|
| 继续训练 | 原运行目录与匹配配置 | 已提交阶段、学习器检查点、回放额度和已有分片 |
| 开始新训练 | 新目录与 `--weights` 指定的匹配检查点 | 普通权重与模型缓冲区 |
| 对弈或分析 | [导出模型](../reference/model-format_CN.md)与原生配置 | 推理权重 |

## 恢复训练

正常停止后重用原命令，不再传 `--weights`。轮次限制是累计上限。比如第 2 轮已完成，继续到第 4 轮最多再执行两轮。

```bash
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 4
```

学习器从保存状态恢复模型、优化器、训练计数，以及适用的平均权重、随机状态、梯度缩放器和读取游标。进程退出会丢失在途对局、尚未写出的行、搜索树、分支队列和对局随机数流。重启后对局序列可能不同。

## 定位进度

- `config.json`、`source.json` 和 `source.tar.gz` 记录运行输入。请保留目录结构和原路径，阶段文件可能使用绝对路径。
- `state.json` 记录活动阶段。控制器先写完 `rounds/NNNNNN/commit.json`，再推进顶层指针。
- `selfplay/` 保存原始数据，`shuffleddata/` 保存训练快照。未完成的洗牌目录会重建。控制器保留最近两个已提交快照和当前活动快照。
- `train/checkpoint.ckpt` 决定学习器恢复位置。`models/` 中的候选不可变，按 `accepted_model` 查找当前模型，不能按时间戳选择。

按 Ctrl+C 后等待阶段子进程退出，保留目录锁。门控比赛已有决策时直接复用，没有决策时另开一次比赛。

## 从权重开始独立训练

```bash
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/second-go \
  --weights "$PWD/data/first-go/train/checkpoint.ckpt" --iterations 2
```

新运行将初始权重另存至 `initial/`，独立初始化优化器、平均权重和计数器。使用可信且网络配置一致的检查点。
