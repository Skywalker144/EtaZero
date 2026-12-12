# Trace one position through EtaZero

[EtaZero](../../README.md) · [简体中文](architecture_CN.md)

Start at the boundary closest to the question. The same native game state drives self-play, matches and the Web board. Python orchestrates stages and trains networks.

| Question | Read first | Check |
|---|---|---|
| Is a move legal? | [Board history](../../cpp/game/boardhistory.cpp) | Rules, player, full history and terminal state |
| What reaches the network? | [Features](../../cpp/neuralnet/nninputs.cpp) | Physical dimensions, mask, perspective and symmetry |
| Why was a move chosen? | [Search](../../cpp/search) | Root prior, visits, search rule and play temperature |
| Which labels were kept? | [Writer](../../cpp/dataio/trainingwrite.cpp) | Target weights, action indexing, cutoffs and history |
| Which samples were consumed? | [Replay](../../python/etazero/replay.py) | Snapshot, complete batches and file plan |
| Which model plays next? | [Controller](../../python/etazero/run.py) | Exported weights, gatekeeper decision and accepted pointer |

## Two analysis entry points

[JSON analysis](analysis.md) batches independent requests. [GTP](gtp.md) holds one game in a persistent process. The [Web server](../../web/native_server.py) exposes a catalog and state to the browser. The [controller](../../python/etazero/web_app.py) serializes actions and the [session](../../python/etazero/web_session.py) reads native snapshots. For a discrepancy between board and analysis compare the game ID, move number and report perspective before inspecting the network.

## Changing a game

Test legal generation and end conditions first. Then check the action ordering and symmetries in the writer, Python augmentation, model export and native policy decoding. A successful forward pass cannot detect a permutation of otherwise valid actions. See [networks](../algorithms/networks.md) and [protocol tests](../../tests).
