# EtaZero source and license notices

EtaZero as a whole is distributed under the [GNU General Public License, version 3](LICENSE). Individual third-party files and adaptations retain their copyright notices and applicable license terms. This repository distributes source. CUDA, cuDNN, cuBLAS and other separately installed dependencies are supplied by their respective vendors.

## Modified sources

As of 2026-12-13 the EtaZero contributors have modified the KataGo engine, training code, protocols and tools to support additional games, four result channels, Gumbel search, MuZero, synchronous training and a Web interface. The [source record](reference_sources.json) identifies the revisions and adaptations. See the upstream [KataGo overview](https://github.com/lightvector/KataGo/blob/d91ea855110dae533f0aada947b2b7d78cc8a4e1/README.md) and [training history](https://github.com/lightvector/KataGo/blob/d91ea855110dae533f0aada947b2b7d78cc8a4e1/TrainingHistory.md) for that project.

| Source | Use in EtaZero | Notices |
|---|---|---|
| [KataGo](https://github.com/lightvector/KataGo) | C++ engine and PyTorch training pipeline | [David J. Wu and contributors](CONTRIBUTORS) · [Original terms](licenses/KataGo.txt) |
| [Pikafish](https://github.com/official-pikafish/Pikafish) | Modified position handling, move generation and adjudication for Xiangqi | [Authors](cpp/external/pikafish/AUTHORS) · [GPLv3](licenses/Pikafish.txt) |
| [KataGomo](https://github.com/hzyhhzy/KataGomo) | Adapted Gomoku and Hex opening generators | [License](licenses/KataGomo.txt) |
| [Mctx](https://github.com/google-deepmind/mctx) | Adapted Gumbel action selection, completed Q and sequential halving | [Apache 2.0](licenses/Mctx.txt) |
| [MiniZero](https://github.com/rlglab/minizero) | Adapted masked latent normalization | [Apache 2.0](licenses/MiniZero.txt) |

Additional notices are included in [cpp/external](cpp/external), [SHA-2](cpp/core/sha2.cpp), [training code](python/katago/train/LICENSE_AND_AUTHORS) and [Muon](python/muon/LICENSE). Files in [cpp/tests/models](cpp/tests/models) are upstream test fixtures.
