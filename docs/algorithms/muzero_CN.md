# MuZero

[中文首页](../../README_CN.md) · [English](muzero.md)

表征网络只读取根观测，动力学网络根据动作更新隐状态，预测网络在每个隐状态上输出策略、结果概率与辅助估计。

```text
z₀ = representation(observation, globals, metadata?)
zₜ₊₁ = dynamics(zₜ, actionₜ)
policyₜ, valueₜ, auxiliaryₜ = prediction(zₜ)
```

## 树内搜索

根节点由真实棋规过滤动作，根以下使用静态动作域。搜索不能查询真实后继的占用、超级劫或终局，因此预测变化可能包含实战非法着法。把变化落到真实棋盘前需重新校验。网络没有中间奖励头或终局预测头。

隐状态为 FP32 `[B,C+1,H,W]`，最后一个平面是固定棋盘掩码。每个样本在有效格点及全部学习通道上联合做最小最大归一化。跨度小于 `1e-5` 时分母用 `跨度 + 1e-5`，填充区保持零。动作始终按根朝向编码。围棋停一手对应全零动作平面，象棋分别编码起点和终点。回传经过一条边时交换胜负视角。

## 展开训练

展开 K 次转移需要 int64 动作 `[B,K]`，布尔有效掩码 `[B,K+1]` 包含根步。下一次调用动力学网络前移除已结束的样本，避免虚构局面影响批归一化。分支局面可能只有根步有效，有效步的某项监督权重也可能为零。

根步反向系数为 1，未来各步损失的反向系数为 `1/K`。第一次动力学调用不缩放隐状态梯度，之后使用 `hidden_gradient_scale`。日志记录的前向损失不含这些反向乘数。

## 推理

使用 [MuZero GTP 配置](../../configs/baseline_mz/gtp.cfg)并传入完整[模型目录](../reference/model-format_CN.md)。关闭图搜索、子树价值偏差和重复模式效用。初始请求和递归请求分别组批，根缓存无法代替隐状态转移。

[网络实现](../../python/katago/train/muzero_model.py) · [原生局面](../../cpp/neuralnet/muzeroposition.cpp) · [推理组批](../../cpp/neuralnet/muzerobatcher.cpp)
