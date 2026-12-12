# Game records, hints and opening books

[EtaZero](../../README.md) · [简体中文](records_CN.md)

Use the profile matching the game's rules and a compatible model. For a Go record, choose a move within its main line and inspect both the raw evaluation and the search report.

```bash
MODEL=/path/to/model.bin
build/katago evalsgf -config configs/az_go/gtp.cfg -model "$MODEL" \
  /path/to/game.sgf -m 12 -visits 128 -print-json -print-policy -print-root-nn-values
build/katago searchentropyanalysis -config configs/az_go/gtp.cfg -model "$MODEL" \
  -sgf /path/to/first.sgf -sgf /path/to/second.sgf
```

## Check starting positions

All records in an entropy comparison must use the same game. A large policy surprise indicates a disagreement between prior and search. Check the budget and allowed moves before interpreting it. For training starts use `samplesgfs` to sample records or `dataminesgfs` to extract hints. Check legality before running a search on a selected position.

```bash
build/katago viewstartposes -start-poses-file /path/to/positions.txt -check-legality
build/katago viewstartposes -start-poses-file /path/to/positions.txt \
  -config configs/az_go/gtp.cfg -model "$MODEL" -idx 0
```

## Build a small book

Choose a fresh working directory. This example uses [7×7 Tromp–Taylor](../../cpp/configs/book/genbook7tt.cfg). Reusing the same book adds iterations to its existing positions, starting rules and history. Inspect the integrity report as well as the exit code.

```bash
mkdir -p data/book
CFG=cpp/configs/book/genbook7tt.cfg
build/katago genbook -config "$CFG" -model "$MODEL" -book-file data/book/go.katabook \
  -log-file data/book/build.log -num-iters 10 -save-every 2
build/katago checkbook -book-file data/book/go.katabook
build/katago writebook -config "$CFG" -book-file data/book/go.katabook -html-dir data/book/html
```

Use `comparebooks` to compare books and `booktoposes` to export positions. For [Xiangqi](../games/xiangqi.md), preserve piece identity and repetition history. MuZero continuations must be legal on the actual board before they enter the book.
