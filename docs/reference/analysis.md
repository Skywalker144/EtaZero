# JSON analysis

[EtaZero](../../README.md) · [简体中文](analysis_CN.md)

Send one JSON object per line to analyze independent positions concurrently. Run this example from the repository root using the [CPU build](../getting-started/installation.md). It checks framing with random evaluation and requests two turns from a single game.

```bash
build-eigen/katago analysis -config cpp/configs/analysis_example.cfg -model /dev/null <<'JSON'
{"id":"go-1","rules":"tromp-taylor","komi":7.5,"boardXSize":9,"boardYSize":9,"moves":[["B","D4"],["W","F6"]],"analyzeTurns":[0,2],"maxVisits":8,"includePolicy":true}
JSON
```

## Match replies

Read stdout as JSON lines and check `error` and `warning`. Index reports by `(id, turnNumber)`. Expect final reports for turns 0 and 2 in either order. An interim report has `isDuringSearch=true`. For live progress set `reportDuringSearchEvery` in seconds. Closing stdin normally drains queued jobs.

| Field | Meaning |
|---|---|
| `rootInfo.currentPlayer` | Player to move. Read values using the configured report perspective. |
| `winValue`, `drawValue`, `lossValue`, `noResultValue` | Root probabilities for distinct outcomes |
| `winrate` | `(1 + W − L) / 2`. Draw and no result each contribute half. |
| `moveInfos` | Candidates with visits, prior, utility and principal variation. A one-visit root can have no candidates. |
| `policy` | Requested raw policy. Use the game layout when mapping indices. |

## Request controls

Use `initialStones` for point-game setup, then supply moves in order to retain history. For Xiangqi set `game=xiangqi` in the engine config. Use `rules="xiangqi"`, dimensions 9×10, joint moves and optionally `xiangqiFen` followed by the complete sequence in `moves`. For HumanSL supply a compatible secondary model via `-human-model` and select its supported profile. Requests for ownership fail.

Use a fresh ID and `action` for control messages such as `query_version`, `query_models`, `clear_cache`, `terminate` with `terminateId`, or `terminate_all`. [Protocol tests](../../tests/test_analysis.py) exercise errors, overrides, multiple turns and cancellation. For a persistent board use [GTP](gtp.md).
