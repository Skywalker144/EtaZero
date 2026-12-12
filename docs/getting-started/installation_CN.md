# 在 Linux 上安装 EtaZero

[中文首页](../../README_CN.md) · [English](installation.md)

只想用 CPU 体验界面时选择 **Eigen**，需要 GPU 训练时选择 **CUDA**。以下命令从仓库根目录执行。工作台只依赖 Python 3.10 以上版本及标准库。原生构建需要 CMake 3.18.2 或更新版本、支持 C++20 的编译器、zlib 和 libzip。

```bash
git clone https://github.com/Skywalker144/EtaZero.git
cd EtaZero
```

## 在 Debian 或 Ubuntu 上用 CPU 预览

```bash
sudo apt install build-essential cmake git python3 libeigen3-dev libzip-dev zlib1g-dev
cmake -S cpp -B build-eigen -DUSE_BACKEND=EIGEN -DBUILD_DISTRIBUTED=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build-eigen --parallel 2
bash web/webui.sh --preview --binary build-eigen/katago
```

打开[工作台](http://127.0.0.1:8766)。看到 32 枚棋子的象棋棋盘，说明页面已连通 HTTP 服务和 GTP 引擎。用 Eigen 时保留 `--binary`，省略它会触发 CUDA 构建。详见[工作台操作](web_CN.md)。

## CUDA 训练环境

以下示例面向已安装匹配 NVIDIA 驱动的 Linux x86-64 主机。构建脚本在 `pytorch` Conda 环境中查找 NVCC，通过 `nvidia.cudnn` 定位 cuDNN 9，通过 `nvidia.cu13` 定位 cuBLAS 13。已有同名环境时请先检查依赖。新建环境可参考下面的 Python 3.10 与 CUDA 13.2 组合。

```bash
conda create -n pytorch -c nvidia -c conda-forge python=3.10 pip cmake make git \
  gcc_linux-64=15 gxx_linux-64=15 libzip zlib cuda-nvcc=13.2 cuda-cudart-dev=13.2
conda activate pytorch
python -m pip install torch==2.12.0 --index-url https://download.pytorch.org/whl/cu132
python -m pip install numpy scipy matplotlib psutil packaging tensorboard
python -c 'import nvidia.cudnn, nvidia.cu13, torch, triton; print(torch.__version__, torch.cuda.get_device_name(0))'
```

下面根据第一张可见 GPU 的计算能力选择架构。编译时主机内存紧张可设置 `BUILD_JOBS=1`。

```bash
export CUDA_ARCHITECTURES=$(python -c 'import torch; print("%d%d" % torch.cuda.get_device_capability(0))')
bash scripts/build.sh
bash scripts/run.sh --version
bash scripts/run.sh native version
ctest --test-dir build --output-on-failure
```

第一条版本命令读取 `VERSION`，第二条显示底层引擎标识与后端。训练控制器要记录源码提交，请使用有提交记录的 Git 仓库。从源码压缩包构建推理引擎时可向 CMake 或构建脚本传入 `-DNO_GIT_REVISION=ON`。接下来可[运行训练样例](quickstart_CN.md)或查看[后端选项](../../Compiling_CN.md)。
