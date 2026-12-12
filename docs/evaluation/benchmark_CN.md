# 测量搜索与推理

[中文首页](../../README_CN.md) · [English](benchmark.md)

以下示例对同一个围棋模型进行测量。棋盘尺寸需在模型支持范围内。扫描线程数时固定后端、设备和模型。

```bash
MODEL=/path/to/model.bin
build/katago benchmark -config configs/az_go/gtp.cfg -model "$MODEL" \
  -threads 1,4,8 -visits 200 -numpositions 10
build/katago benchmarknn -config configs/az_go/gtp.cfg -model "$MODEL" \
  -boardsize 9,13,19 -batch-size 16 -warmup 20 -iterations 200 -json
```

## 选择指标

**搜索**测量包含组批与推理的搜索循环。初始化、预热和重建棋谱不计入测量区间。可用 `-sgf` 提供有代表性的局面序列。扫描线程数时引擎会推导批量，可用 `-fixed-batch-size` 等选项显式约束。

**推理**单独测量网络计算。MuZero 使用三组件目录和对应配置，指定 `-muzero-operation both` 分别观察初始与递归开销。满批吞吐较高的设置也可能让单局交互等待更久。

记录命令、精度、后端、设备、局面和多次测量的波动。更换精度后应对照已知参考检查输出。棋力需要通过[比赛](matches_CN.md)评估。
