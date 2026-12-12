# 对弈、分析与复盘

[中文首页](../../README_CN.md) · [English](web.md)

## 选择起点

完成[对应后端的构建](installation_CN.md)后，按需选择下面一条命令。第一条无需模型，第二条扫描已经提交的训练轮次，第三条指定独立模型和推理配置。

```bash
bash web/webui.sh --preview --binary build-eigen/katago
bash web/webui.sh --binary build/katago --models-dir data
bash web/webui.sh --binary build/katago --model /path/to/model.bin --config-dir configs/az_gomoku
```

`--preview` 使用随机评估，从象棋开始，可通过「棋规」切换棋类。原生引擎处理合法着法与悔棋，随机策略和估值没有棋力参考意义。

加载训练模型时选用[匹配的配置](../reference/model-format_CN.md)。`--config` 接收文件，`--config-dir` 在目录中查找 `gtp.cfg`，二选一。远程运行可加 `--no-open`，在本地执行 `ssh -L 8766:127.0.0.1:8766 user@host`，然后打开[棋盘](http://127.0.0.1:8766)。同一服务下的多个标签页共享一局。

## 复盘一条变化

1. 选「手动双方」分别落子。象棋先点棋子再点目标位置。「人机对弈」中可选执子方和引擎预算。
2. 按 **A** 分析。悬停候选着预览主变化，点击固定，再用落子按钮执行所选着法。预览不会改变历史。
3. 用 **← / →** 回看。想从历史局面继续就创建分支，按 **End** 返回当前局面。**U** 在手动模式撤回一手，在人机模式回到上次人工落子之前。
4. **S** 让引擎走一步，**Esc** 取消选择或停止搜索，**F** 切换专注模式，**?** 查看快捷键。

PUCT 可持续分析。Gumbel 完成一次有界搜索后保留末帧，须设置有限的访问或模拟次数，开启后台思考时另设对应上限。

## 常见问题

- **没有模型**　选择包含 `config.json`、`state.json` 和已提交轮次的运行目录或其父目录。独立文件用 `--model`。训练 checkpoint 不能直接对弈。
- **缺少推理配置**　指定对应棋类和算法的原生配置。工作台不读取训练用的 `.local` 覆盖。
- **导入局面**　SGF 可恢复着法序列。导入象棋 FEN 会建立新的历史起点，需要裁决重复时请保留完整棋谱。
- **数值与预期不同**　核对报告视角和手数。[分析协议](../reference/analysis_CN.md)解释了获胜概率与显示得分率的区别。
