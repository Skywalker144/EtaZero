# Elo 与模型选择

[中文首页](../../README_CN.md) · [English](elo.md)

手动指定选手用 `match`，按训练历史建立赛程用 `arena`，需要持续追加并复用已完成的配对对局时用 `autoelo`。在同一棋类的训练目录中发现模型，消耗 GPU 时间前先预览实际配对。

```bash
bash scripts/run.sh arena --data data/go-pair/runs --config configs/match/go.cfg \
  --output-dir data/go-arena --stride 2 --neighbors 1 --games-per-pair 20 --dry-run
bash scripts/autoelo.sh --data data/go-pair/runs --config configs/match/go.cfg \
  --output-dir data/go-elo --sample-seconds 3600 --final-cross --dry-run
```

## 选点与复用

去掉 `--dry-run` 即可比赛。按模型首次被接受的时刻加入历史，未通过的候选和重复沿用的模型不会产生新选手。`--sample-seconds` 在已覆盖的时间网格上选最近模型，距离相同时选较早轮次。图中保留实际时间。计时不完整或失效时不能进行等时间比较。

`--neighbors` 连接同组内相邻模型。`--final-cross` 增加各组最后选中模型之间的比赛。比较图须连通。`autoelo` 对同一兼容配对提高局数时只补缺局。已完成会话可用 `bash scripts/autoelo.sh --output-dir data/go-elo/latest --fit-only` 重拟合。

## 解读刻度

- `--anchor` 指定相对零点。`stderr` 表示与锚点差值的标准误，锚点自身误差为零是定义所致。
- Elo 拟合时和棋与无结果各计半分，逐局记录仍分列。`--prior-games` 控制先验强度，`--first-player-advantage` 可拟合先手优势。
- 相同访问量所需时间可能不同。报告设备、推理精度、预算、局数与实际采样的训练时间。同一权重重复比赛不能测量不同训练种子的波动。
