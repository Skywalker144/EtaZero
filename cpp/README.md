# Native engine · 原生引擎

[Build / 构建](../Compiling.md) · [中文构建指南](../Compiling_CN.md) · [Architecture](../docs/reference/architecture.md) · [架构](../docs/reference/architecture_CN.md)

| Task / 任务 | Entry / 入口 |
|---|---|
| Rules, history and actions / 规则、历史与动作 | [game](game) |
| Prior, selection, backup / 先验、选边与回传 | [search](search) |
| Features, inference and model loading / 特征、推理及模型加载 | [neuralnet](neuralnet) |
| Self-play, initialization, matches / 自对弈、初始化与比赛 | [program](program) |
| Records and training samples / 棋谱与训练样本 | [dataio](dataio) |
| GTP and JSON / 协议 | [GTP](command/gtp.cpp) · [JSON](command/analysis.cpp) |
| Test cases / 测试 | [tests](tests) |

Run the executable from the repository root. Use native configuration files for direct engine commands. The controller translates sectioned profiles before calling the engine.

从仓库根目录启动引擎。直接调用原生命令时传入原生配置。分节训练配置由控制器转换后再交给引擎。
