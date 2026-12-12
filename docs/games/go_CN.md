# 围棋

[中文首页](../../README_CN.md) · [English](go.md)

[训练环境](../../configs/baseline_az/env.cfg) · [对弈配置](../../configs/az_go/gtp.cfg) · [规则引擎](../../cpp/game/boardhistory.cpp)

## 设置条件

画布决定输入张量的尺寸上限。`bSizes` 和 `bSizeRelProbs` 定义采样分布。只训练九路时同时设 `bSizes=9`、`bSizeRelProbs=1` 和 `allowRectangleProb=0`，画布可以比实际棋盘大。要复现单一规则，还需为劫争、计分、税制、自杀和按钮各选一个值。

`komiMean` 表示固定的整数或半整数贴目。分支对局保留原局贴目。比较模型时固定贴目与规则，或给出采样分布。

## 对局结束与计分

停一手属于策略动作。提子、超级劫和地盘规则下的后续清算阶段都依赖历史。SGF 使用 `GM[1]`。当前棋盘不足以判断合法性时应重放着法序列，局面图无法恢复此前的劫争。

网络预测结果，规则引擎负责终局计分。GTP 的 `final_score` 要求对局已正常结束且未认输。未终局时使用[局面分析](../reference/analysis_CN.md)。接口不提供归属图或目差预测。
