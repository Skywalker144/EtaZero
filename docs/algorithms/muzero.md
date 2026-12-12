# MuZero

[EtaZero](../../README.md) · [简体中文](muzero_CN.md)

A single root observation feeds the representation network. Dynamics advances the hidden state using a move. Prediction reads each hidden state to produce the policy, result probabilities and auxiliary estimates.

```text
z₀ = representation(observation, globals, metadata?)
zₜ₊₁ = dynamics(zₜ, actionₜ)
policyₜ, valueₜ, auxiliaryₜ = prediction(zₜ)
```

## Inside the tree

The rules engine filters root moves. Below the root the search uses a static action domain. It cannot query real successors for occupancy, superko or terminal results. A predicted continuation can therefore contain an impossible real move. Recheck any proposed variation on the actual board. There is no intermediate reward or terminal prediction head.

The state has FP32 shape `[B,C+1,H,W]`. Its final plane is a fixed board mask. Each example normalizes all learned channels together over valid cells. A span below `1e-5` uses `span + 1e-5` as denominator. Padding stays zero. Actions remain in the root orientation. Go pass has a zero action plane and Xiangqi has separate source and destination planes. W and L switch perspective on backup.

## Training an unroll

For K transitions the action tensor is int64 `[B,K]`. The boolean `[B,K+1]` mask includes step zero. Remove finished rows before the next dynamics call to keep invented positions out of batch statistics. A side position may have only its root. A valid step can have a zero target weight.

The root gradient multiplier is 1 and each future loss contributes with multiplier `1/K`. The first dynamics call passes hidden gradients without scaling. Later calls use `hidden_gradient_scale`. Logged forward losses do not include the backward multipliers.

## Inference

Use the [MuZero GTP profile](../../configs/baseline_mz/gtp.cfg) and pass the entire [bundle](../reference/model-format.md). Disable graph search, subtree value bias and repeated-pattern utility. Initial and recurrent requests are batched separately. The root cache cannot substitute for a hidden state transition.

[Network](../../python/katago/train/muzero_model.py) · [Native position](../../cpp/neuralnet/muzeroposition.cpp) · [Batching](../../cpp/neuralnet/muzerobatcher.cpp)
