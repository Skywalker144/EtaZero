# 中国象棋

[中文首页](../../README_CN.md) · [English](xiangqi.md)

[环境](../../configs/games/xiangqi/env.cfg) · [棋规](../../cpp/game/xiangqi.cpp) · [走法表](../../python/katago/game/xiangqi.py)

## 坐标与动作

红方先行，对应协议中的 `B`，黑方对应 `W`。实际棋盘为 9×10，列为 a 至 i，行为 0 至 9。初始局面执行 `play B b0c2` 可跳红马。10×10 画布中有一列填充区。切换视角时旋转实际棋盘，起终点同时变换。

策略按 2086 个联合走法编号。观测含一个掩码和八帧历史，每帧十四个棋子平面，共 113 个空间通道及八个全局量。静态动作表也包含可能受阻或导致自将的走法。查询 `kata-get-state` 的 `legalMoves` 可获得当前合法着法。

## 保留历史

引擎使用 Pikafish 的走法生成与裁决逻辑，处理重复、长将、长捉和无进展规则。无合法着法一方判负，包括困毙。相同盘面可能具有不同的历史与估值。

载入 FEN 会建立新的历史起点。若需延续裁决，须保留初始局面及后续走法。EtaZero 的 SGF 使用 `GM[7]SZ[9:10]RU[xiangqi]`，走法形如 `B[b0c2]`。`XQFEN` 保存历史初始局面，`XQHIST` 保存快照之前的着法，`XQTURN` 保存起始手数。外部棋谱软件未必能识别这些扩展。详见[分析协议](../reference/analysis_CN.md)。
