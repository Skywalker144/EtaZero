# Play, analyze and review

[EtaZero](../../README.md) · [简体中文](web_CN.md)

## Select a starting point

Run one command at a time. These examples assume the [corresponding build](installation.md). The first needs no model. The second scans committed runs. The last opens an individual export with its own inference settings.

```bash
bash web/webui.sh --preview --binary build-eigen/katago
bash web/webui.sh --binary build/katago --models-dir data
bash web/webui.sh --binary build/katago --model /path/to/model.bin --config-dir configs/az_gomoku
```

`--preview` selects random evaluation and starts Xiangqi. Use the rules selector to switch games. The native engine handles legal moves and undo. Random policy and value estimates have no playing-strength interpretation.

For a trained model use a [matching profile](../reference/model-format.md). `--config` takes a file, `--config-dir` looks for `gtp.cfg`. Supply only one. Set `--no-open` for a remote machine and use `ssh -L 8766:127.0.0.1:8766 user@host` from your laptop. Open [the board](http://127.0.0.1:8766). One server owns a single session shared by its tabs.

## Review a variation

1. Select **手动双方** to play both sides. For Xiangqi click the source piece and then its destination. In **人机对弈**, choose your color and the engine budget.
2. Press **A** to analyze. Hover over a candidate for its principal variation, click to pin it, then use the play button to commit the move. A preview leaves history untouched.
3. Use **← / →** to inspect history. Branch to continue from a snapshot or press **End** to return to the live position. **U** undoes one move in manual mode or returns to before your move in human play.
4. **S** asks for one engine move. **Esc** cancels a selection or active search. **F** toggles focus and **?** opens shortcut help.

PUCT can keep analyzing. Gumbel finishes a bounded search and leaves the final report visible. Give it a finite visit or playout budget, including a separate limit for pondering.

## Troubleshooting

- **Empty picker** — Choose the parent of a run with `config.json`, `state.json` and committed rounds. Loose files need `--model`. A checkpoint is for training.
- **No inference config** — Point to the matching game and algorithm profile. The Web service does not read training overrides from `.local` files.
- **Position import** — SGF can restore a sequence. Importing Xiangqi FEN starts a new history. Keep the record if you need repetition adjudication.
- **Unexpected scores** — Check the report perspective and selected turn. [Analysis](../reference/analysis.md) distinguishes outcome probability and displayed win rate.
