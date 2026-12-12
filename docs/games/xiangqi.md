# Xiangqi

[EtaZero](../../README.md) · [简体中文](xiangqi_CN.md)

[Environment](../../configs/games/xiangqi/env.cfg) · [Rules](../../cpp/game/xiangqi.cpp) · [Move table](../../python/katago/game/xiangqi.py)

## Coordinates and actions

Red moves first and maps to protocol `B`. Black maps to `W`. On the physical 9×10 board the file goes from a to i and the rank from 0 to 9. From the starting position `play B b0c2` moves a red horse. The 10×10 canvas has one padding column. Rotate the physical board for the opposite perspective and transform both endpoints together.

The policy indexes 2,086 joint moves. Each observation contains a mask and eight history frames of fourteen piece planes, giving 113 spatial channels plus eight global values. The static vocabulary includes moves that may be blocked or expose the general. Query `legalMoves` from `kata-get-state`.

## Preserve history

The engine uses Pikafish move generation and adjudication, including repetition, perpetual check, chase and the no-progress rule. A side without a legal move loses even if not in check. Two identical diagrams can therefore have different histories and different evaluations.

FEN starts a new history. For continued adjudication preserve the starting position and moves. EtaZero SGF uses `GM[7]SZ[9:10]RU[xiangqi]` and moves such as `B[b0c2]`. `XQFEN` stores the original position, `XQHIST` the prefix before the snapshot, and `XQTURN` the starting turn. External viewers may not support these fields. See [analysis](../reference/analysis.md).
