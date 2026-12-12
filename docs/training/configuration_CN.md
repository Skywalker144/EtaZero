# 配置单次训练

[中文首页](../../README_CN.md) · [English](configuration.md)

从 [configs](../../configs) 选择一个目录。前缀 `az`、`gaz`、`mz`、`gmz` 分别对应 AlphaZero、Gumbel AlphaZero、MuZero 和 Gumbel MuZero。后缀 `go`、`gomoku`、`hex`、`xiangqi` 选择棋类。`checks` 下的小型集成样例使用独立原生配置文件。

| 文件 | 调整内容 |
|---|---|
| `env.cfg` | 棋类、画布、棋盘分布、规则和贴目 |
| `net.cfg` | 主干、网络参数和 MuZero 展开 |
| `selfplay.cfg` | 算法、搜索、开局、并发对局和推理 |
| `shuffle.cfg` | 回放窗口、最少行数、分片大小和工作进程 |
| `train.cfg` | 批量、优化器、学习率、精度和权重平均 |
| `run.cfg` | 轮次预算、模型发布、候选筛选和绘图 |
| `gtp.cfg` | Web 与交互对弈专用的原生推理参数 |

## 本地覆盖

`@include` 相对包含它的文件解析，后出现的值可覆盖引入的值。每个分节配置读取完成后还会读取同名 `.local`。将下例写入 `configs/az_go/run.cfg.local` 可只覆盖该入口。若改共享基线的本地覆盖，引用它的其他入口也会受影响。

```ini
[run]
publish_weights = ordinary
auto_plot = false
```

```bash
bash scripts/run.sh check-config --config configs/az_go
bash scripts/run.sh run --config configs/az_go --iterations 2 --dry-run
```

布尔值使用小写 `true` 或 `false`。同一文件同一节的键只定义一次，部分搜索分组共享键空间。[转换器](../../python/etazero/translation.py)最后应用环境参数。启动前检查合并结果。原生 GTP 和比赛配置直接使用平铺的键与包含语法，不自动读取 `.local`。分节训练文件不能直接交给引擎。

若希望共享变体，在同级新建目录，各文件分别引用基线的对应文件。共享配置中避免本机路径。另见[多组实验](experiments_CN.md)。
