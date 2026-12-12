# GTP 会话

[中文首页](../../README_CN.md) · [English](gtp.md)

需要由常驻进程保存一盘棋时使用 GTP。下面用 [Eigen 构建](../getting-started/installation_CN.md)和原生随机评估器检查通信。对弈时将 `/dev/null` 替换成匹配的模型。

```bash
build-eigen/katago gtp -config configs/az_xiangqi/gtp.cfg -model /dev/null <<'GTP'
1 kata-get-state
2 play B b0c2
3 kata-get-state
4 undo
5 quit
GTP
```

普通响应以 `=` 表示成功、`?` 表示失败，回显可选编号，以空行结束。读完分隔符再发送下一条普通请求。示例落子后行动方应为 `W`。标准错误与标准输出分开处理。

| 命令 | 用途 |
|---|---|
| `list_commands`、`kata-get-models` | 检查可用命令与当前评估器 |
| `kata-get-state` | 无需搜索即可读取棋类、尺寸、棋盘、合法动作、行动方、终局与分析视角 |
| `kata-get-history` | 在不改变棋局的情况下读取历史快照 |
| `kata-get-params`、`kata-set-params {"maxVisits":100}` | 查看参数或一次更新多个参数 |
| `genmove B`、`play W D4`、`undo` | 生成并落子、执行指定着法或悔棋 |
| `kata-raw-nn 0` | 查看对称编号 0 的直接网络评估 |
| `kata-get-analysis` | 读取已有搜索，当前局面无搜索结果时返回错误 |
| `loadsgf`、`printsgf` | 载入棋谱或导出当前棋局 |

## 流式分析与取消

```text
kata-analyze B 25 json true pvVisits true noResultValue true
```

报告间隔单位为百分之一秒。发送空行结束响应并读完剩余帧。Gumbel 在预算耗尽时发送末帧。`kata-search_analyze_cancellable` 返回建议或取消结果，不自动落子，确认后用 `play` 执行。在五子棋或 Hex 中用 `kata-suggest-opening` 请求开局时先等待结果，新增输入行会取消生成。

[协议实现](../../cpp/command/gtp.cpp) · [Python 传输](../../python/etazero/gtp.py) · [JSON 字段](analysis_CN.md)
