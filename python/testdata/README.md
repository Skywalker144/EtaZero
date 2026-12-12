# Numerical fixtures · 数值测试数据

Use `etazero_benchmark_1024.npz` for learner checks. It contains 1,024 rows from random self-play on 19×19 boards, 80 global target channels and two future-position planes. `benchmark_data_1024.npz` is an upstream fixture with different targets.

学习器数值检查使用 `etazero_benchmark_1024.npz`。它包含随机自对弈生成的 1024 行十九路样本、80 个全局目标通道和两个未来局面平面。`benchmark_data_1024.npz` 是目标布局不同的上游测试数据。

Generate a separate sample from the repository root using a new output path. Random games will vary.
在仓库根目录指定新路径生成独立样本。随机对局每次可能不同。

```bash
python tests/generate_training_fixture.py --output /tmp/etazero_benchmark.npz
```
