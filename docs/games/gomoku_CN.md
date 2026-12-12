# 五子棋与连珠

[中文首页](../../README_CN.md) · [English](gomoku.md)

[环境](../../configs/games/gomoku/env.cfg) · [棋形判断](../../cpp/game/placement.cpp)

| `game` | 胜负条件 |
|---|---|
| `freestyle` | 五连及以上获胜 |
| `standard` | 恰好五连获胜，单独形成长连不算胜 |
| `renju` | 白方五连及以上获胜，黑方恰好五连获胜，落禁手判负 |

连珠黑方先判断是否形成恰好五连。否则长连、四四或禁手三三判负。活三判定会检查后续着法。禁手仍可落下，落子后由规则引擎裁决。输入分别提供双方视角下的黑方禁手提示。

## 切换规则

[五子棋配置](../../configs/az_gomoku)默认使用自由规则。若要在本地训练连珠，可在 `configs/az_gomoku/env.cfg.local` 中写入以下内容，核对解析后的 `game` 并使用新的运行目录。

```ini
[environment]
game = renju
```

```bash
bash scripts/run.sh check-config --config configs/az_gomoku
```

在独立的原生 GTP 配置中将 `game` 和 `rules` 设为同一规则，比赛时另在任务中指定 `game`。SGF 使用 `GM[4]` 并标明 `RU[freestyle]`、`RU[standard]` 或 `RU[renju]`。棋盘为正方形，贴目为零，不可停一手。详见[开局生成](../training/selfplay_CN.md)。
