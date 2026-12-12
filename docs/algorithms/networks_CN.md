# 网络与动作空间

[中文首页](../../README_CN.md) · [English](networks.md)

通过 `net.cfg` 选择主干。网络预设决定深度、通道、块类型和归一化方式。观测与动作布局取决于棋类，网络宽度相同也可能无法互换。

| 棋类 | 输入 | 策略 |
|---|---|---|
| 围棋 | 模型规定的历史、气和规则特征 | 画布点加停一手 |
| 五子棋与 Hex | 5 个空间平面和 8 个全局量 | 画布点 |
| 中国象棋 | 113 个空间平面和 8 个全局量 | 2086 个联合动作 |

棋盘掩码区分真实格点与填充区。五子棋和 Hex 使用模型格式 18，象棋使用格式 19。象棋按起点与位移提取联合动作的单个 logit，具体合法性由局面决定。这两类格式都没有停一手策略头。

## 选择网络预设

- [AlphaZero](../../configs/baseline_az/net.cfg) 的多个输出头共享主干，预测策略、四种结果及[训练目标](training-targets_CN.md)。
- [MuZero](../../configs/baseline_mz/net.cfg) 分别配置表征、动力学与预测网络，`latent_channels` 决定接口宽度。`prediction_blocks=0` 时输出头直接读取隐特征，增加块数会让每一步评估多经过预测主干。
- 变更宽度或块类型前，先检查[预设表](../../python/katago/train/modelconfigs.py)和[网络层](../../python/katago/train/model_pytorch.py)。网络结构不兼容时使用新运行目录。[推理导出](../reference/model-format_CN.md)只携带引擎需要的层。
