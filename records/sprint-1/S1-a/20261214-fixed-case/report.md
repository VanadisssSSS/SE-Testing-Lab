# S1-a 固定算例执行记录

2026-12-14，工作目录为 SE-Testing-Lab 仓库根目录，基线提交 `6571b22`。算例、解析参考和测试来自成员 1 工作区新增文件。复现入口见 [仿真模块说明](../../../../app/deliverable/productservices/simulation/README.md)。

环境为 Windows x64、CPython 3.13.2、pandapower 3.5.6、NumPy 2.4.6、SciPy 1.18.1、pandas 2.3.3。复验设置 `OPENBLAS_NUM_THREADS=1`，依赖兼容性检查通过。

| 执行 | 实际结果 | 原始记录（本地） |
|---|---|---|
| 红灯前 runner 配置 | runner 退出 2。把单文件路径用作测试目录后未找到测试，后续改用真实目录 | `raw/runner-setup/events.jsonl` |
| 红灯 | 测试退出 1。两项测试均执行到 `solve_case`，因目标行为未实现触发 `NotImplementedError` | `raw/runner/01-red.stderr.txt` |
| 首次绿灯 | 测试进程退出 1。OpenBLAS 内存分配失败，归为环境问题 | `raw/runner/02-green.stderr.txt` |
| 重试准备 | runner 拒绝冻结目录中的检查外新增包标识文件。恢复目录至冻结内容，未改测试文件 | `raw/runner/events.jsonl` |
| 绿灯复测 | 两项测试通过，退出 0 | `raw/runner/03-green.stderr.txt` |
| CLI 与解析参考 | 两个入口均退出 0。计算收敛，电压差为 0 p.u.，线路负载率差约 1.95e-12 个百分点 | [解析结果](reference.json)、[pandapower 结果](result.json) |

用例检查真实结果、对象标识、单位对应的数值容差、有限性和两次独立求解一致性。容差待组长与成员 4 核准。原始输出及事件记录位于本地 `raw/`，索引中记录 SHA-256，归档用工作区路径由成员 5 汇总。
