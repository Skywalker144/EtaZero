# Go

[EtaZero](../../README.md) · [简体中文](go_CN.md)

[Training environment](../../configs/baseline_az/env.cfg) · [Play profile](../../configs/az_go/gtp.cfg) · [Rules engine](../../cpp/game/boardhistory.cpp)

## Set the conditions

The canvas bounds the tensor dimensions. `bSizes` and `bSizeRelProbs` define the sampling distribution. For a 9×9-only training run set `bSizes=9`, `bSizeRelProbs=1` and `allowRectangleProb=0` together. A larger canvas can still be used. To reproduce a single rule set also select a single ko rule, scoring rule, tax rule, suicide setting and button setting.

`komiMean` specifies fixed integer or half-integer komi. Forking preserves the original game komi. When comparing checkpoints hold komi and rules fixed or publish the sampling distribution.

## Ending a game

Pass is a policy action. Captures, superko and territory-scoring encore phases depend on history. SGF uses `GM[1]`. Replay a sequence when the current board cannot determine legality. A final board diagram cannot recover earlier ko states.

The network predicts outcomes. The engine scores a completed game under its rules. GTP `final_score` requires a finished, non-resigned game. Use [analysis](../reference/analysis.md) for a live position. Ownership and score estimates are unavailable.
