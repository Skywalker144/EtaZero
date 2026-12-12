# EtaZero

**在同一个自对弈强化学习框架中训练和比较围棋、五子棋、Hex 与中国象棋模型。**

[English](README.md) · [安装与编译](docs/getting-started/installation_CN.md) · [Web 工作台](docs/getting-started/web_CN.md) · [训练配置](docs/training/configuration_CN.md) · [比赛与 Elo](docs/evaluation/matches_CN.md)

EtaZero 基于 [KataGo](https://github.com/lightvector/KataGo) 扩展了多棋类、Gumbel 搜索和 MuZero。C++ 引擎负责棋规、搜索与自对弈，PyTorch 负责网络训练，Python 控制器逐轮调度数据、模型导出和评估。可以直接从浏览器体验棋盘，也可以从零训练自己的模型。

## 无权重体验

在 Debian 或 Ubuntu 上使用 Python 3.10 及以上版本、支持 C++20 的编译器和 CMake 3.18.2 及以上版本。下面的 CPU 构建可以直接用于预览。

```bash
sudo apt install build-essential cmake git python3 libeigen3-dev libzip-dev zlib1g-dev
git clone https://github.com/Skywalker144/EtaZero.git
cd EtaZero
cmake -S cpp -B build-eigen -DUSE_BACKEND=EIGEN -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-eigen --parallel 2
bash web/webui.sh --preview --binary build-eigen/katago
```

打开 [本地工作台](http://127.0.0.1:8766)。初始棋盘为中国象棋，在「棋规」中切换棋类，选择「手动双方」即可轮流落子。可以回看历史、从某一手建立分支，也可以固定候选着并查看后续变化。

棋规和合法着法由原生引擎判定。**预览使用随机评估，着法、胜率和策略数值没有棋力参考意义。** 仓库不附带训练好的 EtaZero 权重。公开的 KataGo 三结果模型无法直接加载到 EtaZero 的四结果网络。

## 选择棋类与算法

表格中每个入口都包含一套训练配置。同列是同一棋类的不同算法。

| 算法 | 围棋 | 五子棋 | Hex | 中国象棋 |
|---|---|---|---|---|
| AlphaZero | [围棋](configs/az_go) | [五子棋](configs/az_gomoku) | [Hex](configs/az_hex) | [象棋](configs/az_xiangqi) |
| Gumbel AlphaZero | [围棋](configs/gaz_go) | [五子棋](configs/gaz_gomoku) | [Hex](configs/gaz_hex) | [象棋](configs/gaz_xiangqi) |
| MuZero | [围棋](configs/mz_go) | [五子棋](configs/mz_gomoku) | [Hex](configs/mz_hex) | [象棋](configs/mz_xiangqi) |
| Gumbel MuZero | [围棋](configs/gmz_go) | [五子棋](configs/gmz_gomoku) | [Hex](configs/gmz_hex) | [象棋](configs/gmz_xiangqi) |

五子棋默认使用自由规则，也支持标准规则与连珠。连珠黑方落禁手判负。Hex 使用不含交换的经典规则。

AlphaZero 在真实棋局上搜索。MuZero 在根节点检查合法着法，树内使用学习到的状态转移。两者均可使用 PUCT 或结合逐轮减半的 Gumbel 根搜索。算法约束见 [Gumbel 搜索](docs/algorithms/gumbel_CN.md)、[MuZero](docs/algorithms/muzero_CN.md) 和 [棋规与架构](docs/reference/architecture_CN.md)。

## 一轮训练如何运行

```mermaid
flowchart TD
    M["已接受模型"] --> S["C++ 自对弈"]
    S --> R["回放与洗牌"]
    R --> T["PyTorch 训练"]
    T --> E["导出候选模型"]
    E --> G{"对局筛选"}
    G -->|关闭或通过| M
    G -->|未通过| P["保留原模型"]
    P --> S
    M --> W["Web · GTP · 比赛"]
```

每轮自对弈固定使用一个模型。训练器从自己的完整 checkpoint 继续更新，即使候选模型未通过比赛筛选也不会回滚训练。发布模型可选择普通权重或 SWA 平均权重。详见[调度与恢复](docs/training/checkpoints_CN.md)。

## 第一次训练

先按[安装指南](docs/getting-started/installation_CN.md)配置 CUDA。下面用单卡运行一个 7 路围棋小样例，检查冷启动、训练和导出流程。独立运行请使用新目录。

```bash
bash scripts/run.sh check-config --config configs/checks/source_go
bash scripts/run.sh run --config configs/checks/source_go --run-dir data/first-go --iterations 2
bash web/webui.sh --binary build/katago --models-dir data/first-go --config-dir configs/az_go
```

第 0 轮用于冷启动，`--iterations 2` 表示执行到第 2 轮。可在 `data/first-go/state.json` 查看已接受模型，阶段日志保存在 `rounds/` 中。在工作台中为该样例选择 **7 路**。小样例只验证流程，棋力比较请使用条件明确的[独立比赛与 Elo 评估](docs/evaluation/matches_CN.md)。

## 文档

| 主题 | 指南 |
|---|---|
| 开始使用 | [安装](docs/getting-started/installation_CN.md) · [首次训练](docs/getting-started/quickstart_CN.md) · [工作台](docs/getting-started/web_CN.md) |
| 算法 | [AlphaZero](docs/algorithms/alphazero_CN.md) · [MuZero](docs/algorithms/muzero_CN.md) · [Gumbel](docs/algorithms/gumbel_CN.md) · [搜索](docs/algorithms/search_CN.md) · [网络](docs/algorithms/networks_CN.md) · [监督目标](docs/algorithms/training-targets_CN.md) |
| 棋规 | [围棋](docs/games/go_CN.md) · [五子棋与连珠](docs/games/gomoku_CN.md) · [Hex](docs/games/hex_CN.md) · [中国象棋](docs/games/xiangqi_CN.md) |
| 训练 | [配置](docs/training/configuration_CN.md) · [自对弈](docs/training/selfplay_CN.md) · [轮次预算](docs/training/pipeline_CN.md) · [多组实验](docs/training/experiments_CN.md) · [恢复](docs/training/checkpoints_CN.md) |
| 评估 | [比赛](docs/evaluation/matches_CN.md) · [Elo](docs/evaluation/elo_CN.md) · [性能](docs/evaluation/benchmark_CN.md) · [绘图](docs/evaluation/visualization_CN.md) · [棋谱与开局库](docs/evaluation/records_CN.md) |
| 接口 | [架构](docs/reference/architecture_CN.md) · [GTP](docs/reference/gtp_CN.md) · [JSON 分析](docs/reference/analysis_CN.md) · [模型格式](docs/reference/model-format_CN.md) · [构建后端](Compiling_CN.md) · [ONNX](docs/ONNX_Model_Files_CN.md) |

## 致谢与许可

感谢 David J. Wu 和 KataGo 贡献者。EtaZero 还使用或改编了 KataGomo、Mctx、MiniZero 和 Pikafish 的相关实现。详见[来源版本](reference_sources.json)和[署名与声明](NOTICE.md)。

EtaZero 整体按 [GNU GPL 第 3 版](LICENSE) 发布，各第三方材料保留原有版权声明和许可证。
