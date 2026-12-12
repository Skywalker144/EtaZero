# 追踪一个局面如何经过 EtaZero

[中文首页](../../README_CN.md) · [English](architecture.md)

按要解决的问题选择入口。自对弈、比赛和工作台共用原生棋局状态。Python 负责阶段编排与网络训练。

| 问题 | 代码入口 | 核对要点 |
|---|---|---|
| 某手是否合法 | [棋局历史](../../cpp/game/boardhistory.cpp) | 规则、行动方、完整历史、终局 |
| 网络实际看到了什么 | [特征](../../cpp/neuralnet/nninputs.cpp) | 物理尺寸、掩码、视角、对称 |
| 为什么走这一手 | [搜索](../../cpp/search) | 根先验、访问量、搜索方式、温度 |
| 哪些标签保留下来 | [写入器](../../cpp/dataio/trainingwrite.cpp) | 监督权重、动作索引、截断与历史 |
| 训练消费了哪些样本 | [回放](../../python/etazero/replay.py) | 快照、完整批次、文件计划 |
| 下一轮使用哪个模型 | [控制器](../../python/etazero/run.py) | 导出权重、筛选决策、接受指针 |

## 两种分析入口

[JSON 分析](analysis_CN.md)可以将独立请求组批，[GTP](gtp_CN.md)用常驻进程保存一盘棋。[Web 服务](../../web/native_server.py)向浏览器提供模型目录和状态，[控制器](../../python/etazero/web_app.py)串行执行动作，[会话](../../python/etazero/web_session.py)读取原生快照。若棋盘与分析不一致，先核对棋局 ID、手数和报告视角，再追查网络。

## 修改棋规时

先验证合法着法与终局条件，再检查写入器、Python 增强、模型导出与原生策略解码之间的动作顺序及对称变换。仅靠前向计算成功无法发现动作索引错位。详见[网络布局](../algorithms/networks_CN.md)与[协议测试](../../tests)。
