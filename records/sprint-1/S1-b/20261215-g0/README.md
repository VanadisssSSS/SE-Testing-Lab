# G0 v1 复验 · 2026-12-15

合入 442ba2c 后保留完整服务依赖和独立算例。Windows CPython 3.13.2 全新环境，uv pip sync --offline 按 requirements.txt 安装 31 包，uv pip check 通过。OPENBLAS_NUM_THREADS=1。命令与实际输出见 [算例](case.txt)、[HTTP](http.txt)，12 项通过。

docker build -t se-testing-simulation:s1-g0 app/deliverable/productservices/simulation 构建镜像 99d391eda3b1。容器通过 Docker 内置健康检查。使用本地上轮 smoke.py 从回环端口检查真实计算和未知 ID，见 [输出](docker.txt)。历史原始运行目录由成员 1 本地保留，待成员 5 归档。
