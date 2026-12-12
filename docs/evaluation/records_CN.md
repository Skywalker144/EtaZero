# 棋谱、提示局面与开局库

[中文首页](../../README_CN.md) · [English](records.md)

使用与棋类规则匹配的配置和模型。下面从围棋棋谱主线选择手数，对照原始网络估值与搜索报告。

```bash
MODEL=/path/to/model.bin
build/katago evalsgf -config configs/az_go/gtp.cfg -model "$MODEL" \
  /path/to/game.sgf -m 12 -visits 128 -print-json -print-policy -print-root-nn-values
build/katago searchentropyanalysis -config configs/az_go/gtp.cfg -model "$MODEL" \
  -sgf /path/to/first.sgf -sgf /path/to/second.sgf
```

## 检查起点

汇总搜索熵时，棋谱必须属于同一棋类。策略惊讶度高表示先验与搜索分布差异较大，解读前先核对访问预算与允许动作。训练起点可用 `samplesgfs` 从棋谱采样，或用 `dataminesgfs` 挖掘提示着法。先检查合法性，再搜索选定位置。

```bash
build/katago viewstartposes -start-poses-file /path/to/positions.txt -check-legality
build/katago viewstartposes -start-poses-file /path/to/positions.txt \
  -config configs/az_go/gtp.cfg -model "$MODEL" -idx 0
```

## 建立小型开局库

选择新的工作目录。下例使用[七路 Tromp–Taylor 配置](../../cpp/configs/book/genbook7tt.cfg)。复用开局库时会保留已有局面、初始规则与历史，在此基础上增加迭代。检查完整性时要同时阅读报告和退出码。

```bash
mkdir -p data/book
CFG=cpp/configs/book/genbook7tt.cfg
build/katago genbook -config "$CFG" -model "$MODEL" -book-file data/book/go.katabook \
  -log-file data/book/build.log -num-iters 10 -save-every 2
build/katago checkbook -book-file data/book/go.katabook
build/katago writebook -config "$CFG" -book-file data/book/go.katabook -html-dir data/book/html
```

用 `comparebooks` 比较开局库，`booktoposes` 导出起点。处理[象棋](../games/xiangqi_CN.md)时保留棋子类型和重复历史。MuZero 预测的后续变化须在真实棋盘上合法才能写入开局库。
