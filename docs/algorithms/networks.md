# Networks and action spaces

[EtaZero](../../README.md) · [简体中文](networks_CN.md)

Select a trunk in `net.cfg`. A preset specifies depth, channel counts, blocks and normalization. The game determines the observation and action layout. Two models with the same width can be incompatible.

| Game | Input | Policy |
|---|---|---|
| Go | Board history, liberties and rule features selected by the model | Canvas points plus pass |
| Gomoku and Hex | 5 spatial planes and 8 global values | Canvas points |
| Xiangqi | 113 spatial planes and 8 global values | 2,086 joint moves |

The board mask distinguishes physical cells from padding. A placement network uses model format 18. Xiangqi uses format 19. Its policy gathers a source square and displacement into a single action logit. Legality depends on the position. Neither family has a pass head.

## Choosing a preset

- [AlphaZero](../../configs/baseline_az/net.cfg) uses one network with a shared trunk. Its heads predict a policy, four results and [training targets](training-targets.md).
- [MuZero](../../configs/baseline_mz/net.cfg) specifies representation, dynamics and prediction independently. `latent_channels` determines their interface. With `prediction_blocks=0` the heads read the latent features directly. Increasing it adds a prediction trunk to every evaluated step.
- Inspect [model presets](../../python/katago/train/modelconfigs.py) and [network layers](../../python/katago/train/model_pytorch.py) before changing width or block type. Start a new run for an incompatible architecture. [Inference exports](../reference/model-format.md) contain only the layers the engine needs.
