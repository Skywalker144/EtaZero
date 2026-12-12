# ONNX 计算图格式

[中文首页](../README_CN.md) · [English](ONNX_Model_Files.md)

ONNX Runtime 后端支持围棋、五子棋、Hex 与象棋的普通网络。请使用独立的 [ONNX 构建](../Compiling_CN.md)。MuZero 需要支持递归推理的后端。这里的 TensorRT 不执行格式 18、19 的模型。

## 导出

```bash
build-onnx/katago dumponnx -model /path/to/model.bin -out model.onnx -nn-x-len 19 -nn-y-len 19
```

运行时缓冲区须与导出尺寸匹配。`-require-exact-nnlen` 会省略掩码，要求实际棋盘填满缓冲区。小棋盘使用含掩码的图。用于比赛前，先用两种导出对照同一局面的结果。

## 张量名称

外部张量使用 FP32 NCHW，批量 N 动态，空间尺寸 Y 和 X 固定。请按表中顺序声明输入。棋盘掩码与空间通道 0 一致。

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

## 元数据

请对照[构图器](../cpp/neuralnet/onnxmodelbuilder.cpp)和[加载器](../cpp/neuralnet/desc.cpp)。`katago.metadataVersion` 标识计算图契约，`katago.modelVersion` 决定特征与解码。填写 `katago.name`、输入输出通道数、`katago.build.nnXLen`、`katago.build.nnYLen` 和 `katago.build.requireExactNNLen`。保留导出时的元数据编码、规则偏好和 `katago.postProcess.*` 乘数。即使张量形状相同，这些值也会改变数值语义。

除 `katago.info.` 信息字段外，无法识别的 `katago.` 键会导致加载失败。图布局、缩放与精度选项应和导出时一致。参见[文件往返测试](../cpp/tests/testonnxmodelfile.cpp)。
