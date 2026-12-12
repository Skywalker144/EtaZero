# GTP sessions

[EtaZero](../../README.md) · [简体中文](gtp_CN.md)

Use GTP when one long-lived process should own a board. This smoke test uses the [Eigen build](../getting-started/installation.md) and the native random evaluator. Replace `/dev/null` with a compatible model for actual play.

```bash
build-eigen/katago gtp -config configs/az_xiangqi/gtp.cfg -model /dev/null <<'GTP'
1 kata-get-state
2 play B b0c2
3 kata-get-state
4 undo
5 quit
GTP
```

An ordinary response begins with `=` on success or `?` on failure, echoes the optional ID and ends with an empty line. Read through the delimiter before sending another ordinary request. After the move the player should be `W`. Keep stderr separate from stdout.

| Command | Use |
|---|---|
| `list_commands`, `kata-get-models` | Discover commands and active evaluators |
| `kata-get-state` | Read game, dimensions, board, legal moves, player, terminal status and analysis perspective without a search |
| `kata-get-history` | Read snapshots without mutating the board |
| `kata-get-params`, `kata-set-params {"maxVisits":100}` | Inspect or update runtime parameters together |
| `genmove B`, `play W D4`, `undo` | Generate and play, apply a given move or roll back |
| `kata-raw-nn 0` | Inspect a direct evaluation at symmetry 0 |
| `kata-get-analysis` | Query an existing search. Fails if there is no result for the position. |
| `loadsgf`, `printsgf` | Load a record or serialize the game |

## Streaming and cancellation

```text
kata-analyze B 25 json true pvVisits true noResultValue true
```

The reporting interval is in hundredths of a second. Send a blank line to end the response and drain the remaining frames. Gumbel emits a final frame after its bounded budget. `kata-search_analyze_cancellable` returns a suggestion or cancellation without playing the move. Send `play` to apply the choice. For a Gomoku or Hex opening, wait for `kata-suggest-opening` to finish before writing more input, since another line cancels generation.

[Protocol implementation](../../cpp/command/gtp.cpp) · [Python transport](../../python/etazero/gtp.py) · [JSON fields](analysis.md)
