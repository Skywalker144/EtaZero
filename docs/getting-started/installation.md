# Install EtaZero on Linux

[EtaZero](../../README.md) · [简体中文](installation_CN.md)

Choose **Eigen** to play with the interface on a CPU. Choose **CUDA** for GPU training. Run commands from the repository root. The workbench needs Python 3.10+ and its standard library. Native builds require CMake 3.18.2+, a C++20 compiler, zlib and libzip.

```bash
git clone https://github.com/Skywalker144/EtaZero.git
cd EtaZero
```

## CPU preview on Debian or Ubuntu

```bash
sudo apt install build-essential cmake git python3 libeigen3-dev libzip-dev zlib1g-dev
cmake -S cpp -B build-eigen -DUSE_BACKEND=EIGEN -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-eigen --parallel 2
bash web/webui.sh --preview --binary build-eigen/katago
```

Open [the workbench](http://127.0.0.1:8766). A Xiangqi board with 32 pieces confirms the HTTP and GTP connections. Keep `--binary` when using Eigen. Without it the launcher calls the CUDA build script. See [Web controls](web.md).

## CUDA training environment

The following recipe targets Linux x86-64 with a suitable NVIDIA driver. The build script looks for NVCC in the `pytorch` Conda environment, cuDNN 9 in `nvidia.cudnn` and cuBLAS 13 in `nvidia.cu13`. For an existing environment, inspect it before installing packages. The example targets the Python 3.10 and CUDA 13.2 layout.

```bash
conda create -n pytorch -c nvidia -c conda-forge python=3.10 pip cmake make git \
  gcc_linux-64=15 gxx_linux-64=15 libzip zlib cuda-nvcc=13.2 cuda-cudart-dev=13.2
conda activate pytorch
python -m pip install torch==2.12.0 --index-url https://download.pytorch.org/whl/cu132
python -m pip install numpy scipy matplotlib psutil packaging tensorboard
python -c 'import nvidia.cudnn, nvidia.cu13, torch, triton; print(torch.__version__, torch.cuda.get_device_name(0))'
```

Select the compute capability of the first visible GPU. Set `BUILD_JOBS=1` for a smaller host memory footprint during compilation.

```bash
export CUDA_ARCHITECTURES=$(python -c 'import torch; print("%d%d" % torch.cuda.get_device_capability(0))')
bash scripts/build.sh
bash scripts/run.sh --version
bash scripts/run.sh native version
ctest --test-dir build --output-on-failure
```

The first version command reads `VERSION`. The second prints the native engine identity and backend. A Git checkout with a commit is required for the training controller to record provenance. For inference from a source archive, pass `-DNO_GIT_REVISION=ON` to CMake or the build script. Continue with the [first run](quickstart.md) or [backend options](../../Compiling.md).
