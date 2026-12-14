# E1-c 仿真容器联调记录

2026-12-14，同学 5，Sprint 1，[任务 #13](https://github.com/k0mondor/SE-Testing-Lab/issues/13) 与 [#7 联调清单](https://github.com/k0mondor/SE-Testing-Lab/issues/7#issuecomment-7697648690)。两轮容器内探测均通过。2 号的独立 Java 客户端成功调用真实服务并拒绝未知算例。正式 core 业务路由、角色与页面尚待联调。

## 来源与环境

- 上游 `6571b22` 加本地部署和采集改动。E1-c 单独使用可选 Compose 文件、检查脚本与回归测试。Windows 11、Docker Desktop Linux 引擎 29.10.1、Compose 5.8.1、20 个逻辑 CPU、7.618 GiB 内存。已运行的 core 和控制台来自 E1-a。
- 按 Git blob 标识核对 [#12 的构建文件及临时契约](https://github.com/Thorns-06/SE-Testing-Lab/tree/e76c589ed5587c8dfde65b47b7426102fc86ecea/app/deliverable/productservices/simulation)与 [#10 的 SimulationClient.java](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/946f90ed095531eee8159efaaafa048e56225b5f/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java)。使用隔离目录运行，代码归各模块 PR 维护。
- [首次在线构建](evidence/commands.md#image)在下载 SciPy 期间达到采集上限 960 秒。改用 PyPI 的同版本 CPython 3.13 Linux x86_64 wheel，按官方 SHA-256 逐个验证 31 个包，含 pandapower 间接依赖 colorama。临时构建目录只改依赖安装步骤，通过 BuildKit 只读挂载 wheel 目录，执行 `python -m pip install --no-index --find-links=/wheels -r requirements.txt` 和 `python -m pip check`。[缓存构建通过](evidence/commands.md#image-local)，镜像 `se-testing-lab/simulation:verified-e76c589`，运行用户 `10001:10001`。
- [运行状态](evidence/commands.md#runtime)显示 3 个 Kafka 容器在本轮接入前已因内存不足退出，退出码 137。此环境仅验证 core 容器到仿真服务的 HTTP 路径及独立客户端。完整基础设施与依赖消息队列的业务验收仍待资源条件满足后复测。

## 预期与实测

| 检查 | 验收条件 | 实际结果 |
|---|---|---|
| Compose 拓扑 | 仿真服务与 core 共用 `sconnect_net`，无宿主机端口映射 | [初测失败](evidence/commands.md#network-red)，仅发现 core 和 console。加入覆盖文件后[复测通过](evidence/commands.md#network-green)。容器运行时再次核对通过 |
| 健康与求解 | 从 core 容器访问 `simulation:8080`，健康检查和固定算例均返回 200 | [首轮](evidence/commands.md#core-probe)和[复跑](evidence/commands.md#repeat-probe)均为 healthy，`two-bus-20kv-v1` 收敛，节点和线路 ID 符合约定 |
| 数值 | 采用 [S1-a 解析参考](https://github.com/Thorns-06/SE-Testing-Lab/blob/1dcec3c78480632b5f420b09d15a32a4a88a4165/records/sprint-1/S1-a/20261214-fixed-case/reference.json)及候选绝对容差 `1e-8` p.u.、`1e-5` 个百分点 | BUS-SLACK 为 1.0 p.u.，BUS-LOAD 为 0.9991989968543008 p.u.，LINE-1 为 30.16272930776498%，均在容差内。容差待 4 号及组长确认 |
| 未知算例 | `missing` 返回 404 和 `UNKNOWN_CASE` | 两次均通过。独立 Java 客户端将非 200 映射为通用异常，业务层错误映射待确认 |
| 资源观察 | 记录每次检查结束时的 `docker stats` | CPU 为 19.26% 和 0.01%，内存为 126 MiB 和 129.2 MiB。两次瞬时采样，持续负载与峰值待 E2 测量 |
| 回归 | 配置、数值比对、失败处理和已有部署测试 | [独立分支 9 项](evidence/commands.md#isolated)通过。含 #3 启动测试的[本地工作区 12 项](evidence/commands.md#deploy-final)通过 |

## 复验

按[部署指南](../../../../deploy/README.md)准备 core 和仿真服务，运行 `python -B deploy/check_simulation.py`。使用 [ClientSmoke.java](ClientSmoke.java) 复核 #10 时，指定已核对的 Java 源文件，JDK 25 编译输出保存在临时容器中。下例从仓库根执行，需先将上述固定提交的 `SimulationClient.java` 保存到 `.tmp/b1b/`。

```powershell
$src = (Resolve-Path .tmp/b1b/SimulationClient.java).Path
$check = (Resolve-Path records/sprint-1/E1-c/20261214-compose/ClientSmoke.java).Path
docker run --rm --network sconnect_net --pull never `
  --mount "type=bind,src=$src,dst=/src/SimulationClient.java,readonly" `
  --mount "type=bind,src=$check,dst=/src/ClientSmoke.java,readonly" `
  --workdir /tmp se-testing-lab/builder:jdk25-node22 sh -c 'javac -d /tmp /src/SimulationClient.java /src/ClientSmoke.java && java -cp /tmp ClientSmoke'
```

[Java 实测响应](evidence/commands.md#client)由独立客户端取得。另用检查脚本的 `check_result` 对其 JSON 逐项比对通过。正式 core 接口仍依赖 G0 和 B1 配置，后续需通过真实账号复核授权、错误映射和页面结果。

## DSH 四角色复核

DSH 0.2.2-rc.5、DeepSeek-V4.1-Flash。隔离工作区只使用公开契约和脱敏运行数据。四角色复核由项目经理分派，测试工程师用 PowerShell 独立比较数值，输出 `E1C_TOLERANCE_PASS=True`。Docker 和 Java 运行证据由同学 5 的本机命令采集，四角色会话发生在初轮实测之后。

| 可见导出 | 会话 ID |
|---|---|
| [项目经理](evidence/project-manager.md) | `session-00ea94d4-b277-4236-b905-2df268aeeffd` |
| [需求分析师](evidence/requirements-analyst.md) | `1c7f9fbf-ddd1-49fc-b52b-0623f07d134e` |
| [开发工程师](evidence/developer.md) | `71b2d304-4e84-4702-b27c-c5d5cfe65c31` |
| [测试工程师](evidence/test-engineer.md) | `0aad0e42-b5f7-465d-aae9-eb988b59caac` |

[共享 SHA-256 清单](evidence/SHA256SUMS.txt)覆盖四份可见导出与[命令证据](evidence/commands.md)。已移除本机持久化路径，统一换行并清理行尾空白，按 GitHub Raw 文件校验。原始输出与缓存留在本机。
