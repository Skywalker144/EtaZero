# 搜索与结果价值

[中文首页](../../README_CN.md) · [English](search.md)

## 选边与回传

PUCT 同时考虑后续局面的价值和由先验加权的探索奖励。典型探索项 `P(a) × sqrt(N) / (1 + N(a))` 可以解释为何先验较高、访问较少的着法仍能获得访问。[实际选边逻辑](../../cpp/search/search.cpp)还考虑未访问动作的初始估值、探索系数、子节点权重与并发任务。在途评估可以影响分配，但尚未贡献已完成价值。

多个搜索线程可将叶节点合批推理。增加批量可能提高吞吐，也可能推迟其他路径需要的价值回传。应在目标棋盘和模型上联合测试线程数与批量。

## 价值视角

将胜、和、负、无结果的概率转换到白方视角，依次记作 W、D、L 和 NR。白方搜索效用为

```text
U = winLossUtilityFactor × (W − L) + noResultUtilityForWhite × NR
```

和棋贡献零。若 W=0.5、D=0.2、L=0.3、NR=0，报告的 `winrate` 按 `(1 + W − L) / 2` 计算为 0.6，实际获胜概率为 0.5。比较分析结果前先检查 `reportAnalysisWinratesAs`。

## 复用范围

普通 PUCT 可按配置跨手复用树或启用图搜索。合并局面时需考虑规则、历史与行动方。Gumbel 每次重新建树。MuZero 的隐状态没有真实棋盘的转置身份，因此关闭图搜索。详见 [Gumbel](gumbel_CN.md)、[MuZero](muzero_CN.md) 和[性能测试](../evaluation/benchmark_CN.md)。
