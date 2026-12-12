# 比较两个模型

[中文首页](../../README_CN.md) · [English](matches.md)

先选择对应棋类的[比赛配置](../../configs/match)。这些文件定义棋规、开局分布和搜索参数，参赛者在任务中指定。下面以两个支持九路的普通围棋网络为例，保存为 `configs/go_pair/match.cfg`。将两个路径替换为固定的导出模型。

```ini
@include ../match/go.cfg
bSizes = 9
bSizeRelProbs = 1
allowRectangleProb = 0
numGameThreads = 1
numBots = 2
numGamesTotal = 20
botName0 = baseline
nnModelFile0 = /path/to/first/model.bin
botName1 = candidate
nnModelFile1 = /path/to/second/model.bin
```

```bash
bash scripts/run.sh match --config configs/go_pair/match.cfg --output-dir data/go-match --anchor baseline
bash scripts/run.sh match --output-dir data/go-match --fit-only --anchor baseline
```

## 如何读结果

- 示例继承了围棋规则分布。只测单一规则时须明确固定各项规则。到[公共配置](../../configs/match/common.cfg)核对访问量、认输、温度与并发。20 局用于演示流程，估计误差可能很大。
- 若第 1 号选手使用 MuZero，传入模型目录并指定 `useMuZero1=true`、`useGraphSearch1=false`、`subtreeValueBiasFactor1=0` 和 `avoidRepeatedPatternUtility1=0`。独立选择搜索方式，Gumbel 需满足[组合约束](../algorithms/gumbel_CN.md)。
- 沿用相同目录和输入可以续赛。`results/plan.json` 保存赛程，每个 `results/game-N.json` 保存一局已完成比赛。中断的对局重开时可能获得不同开局。改变条件时另用目录。
- 先检查 `results/summary.json` 的分色结果与终局原因，再看 `elo.csv` 和 `elo.png`。详见 [Elo 解读](elo_CN.md)。
