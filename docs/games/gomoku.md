# Gomoku and Renju

[EtaZero](../../README.md) · [简体中文](gomoku_CN.md)

[Environment](../../configs/games/gomoku/env.cfg) · [Pattern checks](../../cpp/game/placement.cpp)

| `game` | Win condition |
|---|---|
| `freestyle` | Five or more in a row |
| `standard` | Exactly five. A longer line alone does not win. |
| `renju` | White wins with five or more. Black wins with exactly five and loses by playing a forbidden move. |

Black's Renju test checks an exact five first. Otherwise an overline, double four or forbidden double three loses. The analyzer tests continuations when classifying threes. Forbidden moves remain selectable and are adjudicated after play. The input contains separate black forbidden-point hints for the two perspectives.

## Switch rules

The [Gomoku profile](../../configs/az_gomoku) defaults to Freestyle. For local Renju training put the following in `configs/az_gomoku/env.cfg.local`. Start a new run and inspect the resolved `game` first.

```ini
[environment]
game = renju
```

```bash
bash scripts/run.sh check-config --config configs/az_gomoku
```

Set `game` and `rules` in a separate native GTP profile to the same rule. For matches set `game` in the task. SGF uses `GM[4]` with `RU[freestyle]`, `RU[standard]` or `RU[renju]`. The board is square with zero komi and no pass. See [opening generation](../training/selfplay.md).
