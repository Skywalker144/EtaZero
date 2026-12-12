# Measure search and inference

[EtaZero](../../README.md) · [简体中文](benchmark_CN.md)

Run these examples on one compatible Go export. Choose board sizes within its supported buffer. Keep the backend, device and model fixed when sweeping threads.

```bash
MODEL=/path/to/model.bin
build/katago benchmark -config configs/az_go/gtp.cfg -model "$MODEL" \
  -threads 1,4,8 -visits 200 -numpositions 10
build/katago benchmarknn -config configs/az_go/gtp.cfg -model "$MODEL" \
  -boardsize 9,13,19 -batch-size 16 -warmup 20 -iterations 200 -json
```

## Pick the metric

**Search** measures the search loop including batching and inference. Initialization, warm-up and record reconstruction are outside the measured interval. Supply `-sgf` for a relevant sequence. During the thread sweep the engine derives a batch size unless explicitly constrained, for example with `-fixed-batch-size`.

**Inference** isolates network work. For MuZero pass a bundle and a MuZero profile, then select `-muzero-operation both` to separate initial and recurrent costs. Throughput at a full batch can coexist with high latency on a single interactive board.

Record the command, precision, backend, device, positions and run-to-run variation. Check outputs against a known reference after changing precision. Use [matches](matches.md) for playing strength.
