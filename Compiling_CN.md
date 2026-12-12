# 选择引擎后端

[中文首页](README_CN.md) · [English](Compiling.md)

CPU 预览和 NVIDIA 训练环境见[安装指南](docs/getting-started/installation_CN.md)。可执行文件名为 `katago`。控制器的 `run` 等子命令和工作台可用 `--binary` 指定构建产物。调用原生命令时，直接替换 `build/katago` 路径。

| 后端 | 用途 | 路径示例 |
|---|---|---|
| CUDA | GPU 自对弈和推理，支持普通与递归网络 | `build/katago` |
| Eigen | CPU FP32 推理，支持 MuZero | `build-eigen/katago` |
| OpenCL | 两类网络的设备推理 | `build-opencl/katago` |
| ONNX Runtime | 普通网络的 CPU FP32 推理 | `build-onnx/katago` |

## 可选构建

OpenCL 需要开发头文件、ICD 加载器和设备运行时。ONNX 需要 ONNX Runtime C++ 安装包与 Protobuf，将 `ORT_ROOT` 设为安装前缀。各后端使用独立目录，避免沿用缓存中的后端选择。

```bash
cmake -S cpp -B build-opencl -DUSE_BACKEND=OPENCL -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-opencl --parallel 2

cmake -S cpp -B build-onnx -DUSE_BACKEND=ONNX -DONNXRUNTIME_ROOT="$ORT_ROOT" -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-onnx --parallel 2
```

## 执行提供程序

使用 ONNX Runtime 时在原生配置中设置 `onnxProvider=cpu`、`inputsUseNHWC=false` 和 `onnxUseFP16=false`。见 [ONNX 格式](docs/ONNX_Model_Files_CN.md)。其他提供程序需独立验证数值。PyTorch 训练有单独的设备要求，切换推理后端不会改变学习器设备。

## 验证构建

```bash
build-eigen/katago version
ctest --test-dir build-eigen --output-on-failure
```

在训练环境中，浏览器测试默认使用 `build/katago`。先安装 `pytest` 和 `playwright`，执行 `python -m playwright install chromium` 安装浏览器。

```bash
python -m pytest -q tests/test_web_browser.py -k 'weightless_preview or native_cli_help'
```

[构建选项](cpp/CMakeLists.txt) · [搜索与推理基准](docs/evaluation/benchmark_CN.md)
