# ONNX graph format

[EtaZero](../README.md) · [简体中文](ONNX_Model_Files_CN.md)

The ONNX Runtime backend accepts ordinary networks for Go, Gomoku, Hex and Xiangqi. Use a separate [ONNX build](../Compiling.md). MuZero requires a recurrent backend. TensorRT does not execute model formats 18 or 19 here.

## Export

```bash
build-onnx/katago dumponnx -model /path/to/model.bin -out model.onnx -nn-x-len 19 -nn-y-len 19
```

Match the runtime buffer to the export dimensions. `-require-exact-nnlen` omits masking and requires positions filling the buffer. Use a masked graph for smaller boards. Validate the same position with both exports before using the graph for matches.

## Named tensors

External tensors use FP32 NCHW with a dynamic batch N and fixed spatial dimensions Y and X. Declare inputs in this order. The board mask equals spatial channel 0.

| Tensor / 张量 | Shape / 形状 | Condition / 条件 |
|---|---|---|
| `InputSpatial` | `[N,C,Y,X]` | Features / 空间特征 |
| `InputGlobal` | `[N,G,1,1]` | Global features / 全局特征 |
| `InputMeta` | `[N,M,1,1]` | `metaEncoderVersion > 0` |
| `InputMask` | `[N,1,Y,X]` | Required / 必需 |
| `OutputPolicyPass` | `[N,P,1,1]` | Go only / 仅围棋 |
| `OutputPolicy` | `[N,P×D,Y,X]` | Xiangqi / 象棋 D=50, others / 其他 D=1 |
| `OutputValue` | `[N,4,1,1]` | W/D/L/NR logits |
| `OutputAuxValue` | `[N,2,1,1]` | Variance time and short-term value error / 时间方差相关量与短期价值误差 |

## Metadata

Use the [graph builder](../cpp/neuralnet/onnxmodelbuilder.cpp) and [loader](../cpp/neuralnet/desc.cpp) together. `katago.metadataVersion` identifies the graph contract. `katago.modelVersion` selects features and decoding. Supply `katago.name`, input and output channel counts, `katago.build.nnXLen`, `katago.build.nnYLen` and `katago.build.requireExactNNLen`. Keep the exported metadata encoder, rule preferences and `katago.postProcess.*` multipliers. They affect numerical meaning even when shapes match.

Unknown `katago.` keys fail loading except for informational `katago.info.` keys. Keep the graph layout, scaling and precision settings aligned with the export. See [round-trip tests](../cpp/tests/testonnxmodelfile.cpp).
