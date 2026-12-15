# S1-b 临时 HTTP 服务执行记录

2026-12-14，工作目录为 SE-Testing-Lab 仓库根目录，基线提交 `6571b22`，包含成员 1 工作区的 S1-a 与 S1-b 新增文件。接口按用户同意的临时约定实现，G0 定稿、Java core 真实调用及前端联调待确认。见 [接口及发布说明](../../../../app/deliverable/productservices/simulation/README.md)。

本机为 Windows x64、CPython 3.13.2、pandapower 3.5.6、Flask 3.1.3、Waitress 3.0.2。Docker Engine 29.8.0，镜像基于 Python 3.13.2 slim bookworm。

| 执行 | 实际结果 | 原始记录（本地） |
|---|---|---|
| 红灯 | 退出 1，执行 10 项测试，Flask 骨架缺少目标路由和错误结构 | `raw/runner/01-red.stderr.txt` |
| 绿灯 | 退出 0，10 项通过，测试与红灯完全相同 | `raw/runner/02-green.stderr.txt` |
| 回归 | 退出均为 0，算例 2 项和 HTTP 10 项通过 | `raw/case-regression.txt.stderr.txt`、`raw/http-regression.txt.stderr.txt` |
| Docker 构建 | 退出 0，容器内 `pip check` 通过 | `raw/docker-build.txt` |
| Linux 镜像真实 HTTP | 健康检查 200、真实固定算例 200、未知算例 404。数值与参考值之差均在容差内 | `raw/docker-smoke.txt` |

不收敛、非有限值和内部错误通过在测试中注入相应的求解器或服务行为验证。Docker 冒烟使用真实的固定算例求解。原始命令、退出码、环境和输出索引供成员 4、5 复核。

第二次 Docker 冒烟等待了镜像内置健康检查，实际状态为 `healthy`，运行用户为 `10001:10001`，观测到约 125 MiB 内存占用。该数字来自一次冒烟后的采样，不是性能测试阈值。见 `raw/docker-health.txt`、`raw/docker-memory.txt` 和 `raw/docker-smoke-recheck.txt`。
