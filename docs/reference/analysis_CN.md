# JSON 分析

[中文首页](../../README_CN.md) · [English](analysis.md)

每行发送一个 JSON 对象，可并发分析独立局面。下面从仓库根目录运行 [CPU 构建](../getting-started/installation_CN.md)，用随机评估检查通信，在一盘棋中请求两个手数的结果。

```bash
build-eigen/katago analysis -config cpp/configs/analysis_example.cfg -model /dev/null <<'JSON'
{"id":"go-1","rules":"tromp-taylor","komi":7.5,"boardXSize":9,"boardYSize":9,"moves":[["B","D4"],["W","F6"]],"analyzeTurns":[0,2],"maxVisits":8,"includePolicy":true}
JSON
```

## 匹配响应

逐行解析标准输出，检查 `error` 与 `warning` 字段。以 `(id, turnNumber)` 匹配报告。示例会收到第 0、2 手的最终结果，顺序不固定。中途报告带 `isDuringSearch=true`。需要搜索进度时用秒数指定 `reportDuringSearchEvery`。默认关闭标准输入后会处理完已排队任务。

| 字段 | 含义 |
|---|---|
| `rootInfo.currentPlayer` | 当前行动方。价值按配置的报告视角读取。 |
| `winValue`、`drawValue`、`lossValue`、`noResultValue` | 根节点胜、和、负、无结果的概率 |
| `winrate` | `(1 + W − L) / 2`，和棋与无结果各贡献半分 |
| `moveInfos` | 候选的访问、先验、效用与主变化。只有一次根访问时可能为空。 |
| `policy` | 按请求返回的原始策略，索引须按棋类布局解释 |

## 请求控制

落子类棋种可用 `initialStones` 摆子，再按顺序传入着法以保留历史。象棋需在引擎中配置 `game=xiangqi`，请求使用 `rules="xiangqi"`、9×10 尺寸、联合走法，可用 `xiangqiFen` 指定起点，并在 `moves` 中传入之后的完整走法。使用 HumanSL 时通过 `-human-model` 提供匹配的次级模型，并选择该网络支持的档位。请求归属预测会报错。

控制消息使用独立编号和 `action`，例如 `query_version`、`query_models`、`clear_cache`、带 `terminateId` 的 `terminate` 或 `terminate_all`。[协议测试](../../tests/test_analysis.py)覆盖错误、参数覆盖、多手分析与取消。常驻棋局请使用 [GTP](gtp_CN.md)。
