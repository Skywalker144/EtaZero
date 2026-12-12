# 解读训练曲线

[中文首页](../../README_CN.md) · [English](visualization.md)

在 `run.cfg` 中设置 `auto_plot=true` 可在轮次提交后自动更新。指定输出目录可根据已有观测重建图表，无需加载模型。

```bash
bash scripts/run.sh plot --run-dir data/first-go --output-dir data/first-go-figures
```

| 图片 | 关注问题 |
|---|---|
| `training.png` | 对局结果、有效样本量与训练信号如何变化？ |
| `loss.png` | 哪些监督项造成了损失变化？ |
| `logs/performance.png` | 时间主要用于自对弈、数据准备还是网络更新？ |

比较时统一横轴。生成行数、实际消费样本数和耗时的推进速度各不相同。控制器从已提交墙钟时间中扣除实测的学习器编译时间。计时失效时不能用文件时间补齐。

[绘图程序](../../python/etazero/plotting.py)从阶段日志、学习器指标和已提交计数读取[观测](../../python/etazero/observations.py)，缺测保留为空。常规同步训练没有自动划分验证集，因此可能没有验证曲线。MuZero 前向损失与反向梯度乘数也有区别。损失平稳本身不能证明棋力。
