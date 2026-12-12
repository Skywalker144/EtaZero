# Engine backends

[EtaZero](README.md) · [简体中文](Compiling_CN.md)

Start with [installation](docs/getting-started/installation.md) for the CPU preview or NVIDIA training environment. The executable is named `katago`. The controller and Web launcher both accept `--binary` for alternate builds. Pass the option to the specific controller command, for example `run`. Native commands shown with `build/katago` can use another build directly.

| Backend | Intended use | Example executable |
|---|---|---|
| CUDA | GPU self-play and inference, ordinary and recurrent networks | `build/katago` |
| Eigen | CPU inference in FP32, including MuZero | `build-eigen/katago` |
| OpenCL | Device inference for both families | `build-opencl/katago` |
| ONNX Runtime | Ordinary networks, CPU FP32 path | `build-onnx/katago` |

## Optional builds

OpenCL needs the development headers, ICD loader and a device runtime. ONNX requires a C++ ONNX Runtime installation and Protobuf. Set `ORT_ROOT` to its prefix. Use separate directories to avoid carrying over cached backend selections.

```bash
cmake -S cpp -B build-opencl -DUSE_BACKEND=OPENCL -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-opencl --parallel 2

cmake -S cpp -B build-onnx -DUSE_BACKEND=ONNX -DONNXRUNTIME_ROOT="$ORT_ROOT" -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-onnx --parallel 2
```

## Execution providers

For ONNX Runtime use `onnxProvider=cpu`, `inputsUseNHWC=false` and `onnxUseFP16=false` in a native config. See the [graph format](docs/ONNX_Model_Files.md). Other providers need independent numerical checks. PyTorch training has its own device requirements. Changing the native inference build does not switch the learner device.

## Verify a build

```bash
build-eigen/katago version
ctest --test-dir build-eigen --output-on-failure
```

In the training environment, browser tests use `build/katago`. Install `pytest` and `playwright` and run `python -m playwright install chromium` before running them.

```bash
python -m pytest -q tests/test_web_browser.py -k 'weightless_preview or native_cli_help'
```

[Build options](cpp/CMakeLists.txt) · [Search and inference benchmarks](docs/evaluation/benchmark.md)
