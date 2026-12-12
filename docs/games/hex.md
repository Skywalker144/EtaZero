# Hex

[EtaZero](../../README.md) · [简体中文](hex_CN.md)

[Environment](../../configs/games/hex/env.cfg) · [Opening settings](../../configs/games/hex/selfplay.cfg) · [Match profile](../../configs/match/hex.cfg)

Black connects the top and bottom edges. White connects the left and right edges. A move places a stone permanently. Connectivity follows the six neighbors of a hexagonal cell. The first completed connection wins. There is no swap action or pass.

## Symmetries and opening balance

Use square boards and zero komi. A 180° rotation preserves both goals. A quarter turn exchanges them, so color-preserving augmentation and inference use only identity and 180° rotation. Do not apply generic square-board reflections to a policy map.

A self-play opening can start from a template, a random fill or first-move rejection sampling. The [match profile](../../configs/match/hex.cfg) selects the first-move procedure and turns off policy initialization. Record these settings when comparing first-player advantage. See [self-play](../training/selfplay.md).

## Records

For a 9×9 board use `GM[11]SZ[9]RU[hex]`. Stones without liberties remain on the board. Use the Hex configuration for [SGF analysis](../evaluation/records.md), even if another network has identical input dimensions.
