# Gumbel 搜索

[中文首页](../../README_CN.md) · [English](gumbel.md)

Gumbel 搜索在固定预算下集中比较一组候选着。[Gumbel AlphaZero](../../configs/gaz_go)使用真实棋局，[Gumbel MuZero](../../configs/gmz_go)使用隐状态转移。

## 根节点如何分配访问

1. 根评估消耗一次访问。预算为 33 且不缩放时，最多剩 32 次可分给动作。
2. 用对数先验加缩放后的 Gumbel 噪声排序，`gumbelMaxConsideredActions` 限制初始候选数。
3. 按逐轮减半计划分配访问，每阶段根据 `log P + 噪声 + 变换后的 Q` 重排并缩小候选集。
4. 默认从完成访问次数并列最高的动作中选评分最高者。`gumbelSampleVisits` 可切换为按访问次数采样。

## 未展开动作怎样参与训练

已访问动作使用父节点行动方视角的边价值。未访问动作的 Q 由原始网络价值与已访问动作的先验加权平均 Q 混合得到，混合权重只计已完成访问。可选的最小最大归一化只在允许的动作上计算。缩放项包含 `(gumbelCVisit + 最大子访问数) × gumbelCScale`。

训练策略在全部允许动作上计算 `softmax(log P + 变换后的 Q)`，覆盖未展开动作并排除根噪声。没有子访问时退化为归一化先验。Q 监督仍要求动作实际被搜索过。

非根可选 PUCT，或最大化分配欠额 `π′(a) − (N(a)+pending(a))/(1+Σ(N+pending))`。并发预留只参与访问分配。启用对称剪枝时，报告中同一代表动作的多个对称副本只能计一次访问。

## 预算约束

关闭图搜索。`maxVisits` 和 `maxPlayouts` 至少一项提供小于 `2^50` 的有限正上限，缩放后也要满足要求。单独设置时间不足，后台思考须单独设置上限。可对照[自对弈噪声](../../configs/algorithms/gumbel.cfg)与 [GTP 配置](../../configs/algorithms/gumbel_gtp.cfg)。

[策略计算](../../cpp/search/gumbel.cpp) · [搜索树实现](../../cpp/search/searchgumbel.cpp)
