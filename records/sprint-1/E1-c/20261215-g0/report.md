# E1-c · G0 v1 部署与客户端复验

2026-12-15，同学 5（VanadisssSSS），Sprint 1，[Issue #13](https://github.com/k0mondor/SE-Testing-Lab/issues/13) 和 [PR #14 评审](https://github.com/k0mondor/SE-Testing-Lab/pull/14#issuecomment-7726816840)。验收依据为 [G0 v1](../../../../docs/architecture.md) 与 [R03、R07](../../../../docs/requirements.md)。

**结论**　内部部署和客户端复查通过。11 个常驻容器运行，Kafka 三节点可用，仿真服务无宿主端口。候选镜像两次求解均符合容差。R07 部分完成，#13 保持开放。

## 版本与环境

- Windows 11、PowerShell 7、Docker Desktop Linux 引擎 29.10.1、20 个逻辑 CPU、7.618 GiB 引擎内存。命令在 `6571b22` 加本地部署、测试及采集变更的工作区执行。提交分支先同步 `442ba2c`。已有 core 和控制台沿用 E1-a 的本地构建，未包含 #10 的控制器。
- [#12 服务](https://github.com/Thorns-06/SE-Testing-Lab/tree/185b0fc0947ce5fba9a72294a2bd94ced4c93811/app/deliverable/productservices/simulation) 在核对期间更新至 `185b0fc`。与 `e76c589` 逐字节比对，Dockerfile、requirements.txt、case.py、service.py 一致。最初检查用 12 月 14 日离线镜像。第二轮在隔离目录按原相对位置放置两个 Compose 文件和四个构建输入，使用空的 core 环境占位文件，仅构建 simulation。未设置上下文覆盖，使用 `SC_SIMULATION_IMAGE=se-testing-lab/simulation:g0-185b0fc`。[原版 Dockerfile 构建](evidence/commands.md#candidate-build)命中缓存。此次构建来自候选提交，#12 合并后还需在 main 复建。
- [#10 客户端](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/2f7cdfe368a1352e9077ada59e75497d8afd0244/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java) 的 Git blob 为 `4657661b125af55c9c39c1fddf05786cef6950da`。核对同版控制器默认配置为 `http://simulation:8080/simulate`、连接 2 秒、请求 5 秒。[一键复核](../../../../deploy/check_client.ps1)在临时 JDK 25 容器编译客户端，从本机只读构建卷提取 Jackson 库。命令见[部署指南](../../../../deploy/README.md#java-客户端复核)。

## 测试过程

| 检查 | 预期与实测 |
|---|---|
| 修订前 | [旧 Java 程序](evidence/commands.md#client-before)将新 Response 当 String，编译失败。[字段测试](evidence/commands.md#schema-red)出现 3 处断言失败，旧检查器会放行多余字段。[旧数据保护测试](evidence/commands.md#guard-red)两项失败，检查出错或发现旧数据仍会继续。 |
| 修订后 | [17 项部署测试](evidence/commands.md#deploy-green)与 [4 项证据采集测试](evidence/commands.md#capture-tests)均通过。[脚本语法、Compose 和实际目录检查](evidence/commands.md#syntax)通过。Bash 入口已检查语法，旧目录异常路径通过 PowerShell 模拟测试。 |
| 候选启动 | [依赖与容器](evidence/commands.md#candidate-up)通过。仅替换无挂载的仿真容器，原有 10 个容器身份不变。再次启动仿真服务身份未变。运行用户 10001，8080 无映射。 |
| 真实请求 | [Java 实测](evidence/commands.md#candidate-java)与 [core 容器内请求](evidence/commands.md#candidate-core)均返回 HTTP 200、two-bus-20kv-v1、收敛、2 个节点与 1 条线路。均收到 404 和 UNKNOWN_CASE。健康接口 200。[两端就绪](evidence/commands.md#candidate-ready)均为 READY。 |
| 错误分类 | [ClientSmoke.java](../../../../deploy/tests/ClientSmoke.java)要求状态和错误码同时匹配。合成 500 INTERNAL_ERROR、500 UNKNOWN_CASE、404 INTERNAL_ERROR 均无法通过未知算例断言。此项为校验器反例，未对线上服务注入故障。 |
| 数值 | BUS-SLACK 为 1，BUS-LOAD 为 0.9991989968543008，LINE-1 为 30.16272930776498%。首轮 Java 的输出交给 [#16 独立检查器](https://github.com/Xx0xX17/SE-Testing-Lab/blob/f187f360ba9e74e6d6503a1779887777c29cd674/tests/fixtures/simulation/check_reference.py)进行[离线复核](evidence/commands.md#independent)，电压误差为 0，线路误差约 1.95×10⁻¹² 个百分点，分别小于 10⁻⁸ 和 10⁻⁵。候选镜像复跑数值相同。 |

## 基础设施与运行边界

[恢复前记录](evidence/commands.md#before-start)显示 Windows 已重启，原有常驻容器退出码为 255，三个 Kafka 均无 OOM 标记。上次节点最后一条日志距启动约 2 小时。Docker 重新上线时写入的退出时间不能用于推算连续运行时长。本次保留已有卷，先恢复基础设施和仿真，再启动应用，最后[复跑 Compose](evidence/commands.md#compose-repeat)，11 个既有容器 ID 均未变化。未重复初始化数据库。

[候选版资源和端口](evidence/commands.md#candidate-status)显示 PostgreSQL、Redis、ZooKeeper、Cassandra、Mailpit 和仿真服务均健康，既有已发布端口仅绑定回环地址。core 与控制台按 READY 判定。Kafka 1、2、3 分别占 461.1、499.2、524.4 MiB，上限均为 1 GiB，未出现新 OOM 或重启。仿真同次采样 141.2 MiB、CPU 0.00%，求解后另一次内存采样 168.1 MiB。这些是瞬时读数。

[集群复查](evidence/commands.md#replication)显示三名投票节点、元数据最大落后 0，219 个主题共 313 个分区，缺主副本和副本不足均为 0，88 个消费组均稳定。263 个单副本分区和 50 个三副本分区与[上次恢复](../20261214-kafka/report.md)一致。尚未完成连续 3 小时同负载观察、故障切换或容量验收。旧容器恢复镜像与数据仅保留在本机。

## 组员归档核对

- [#10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) 的 `2f7cdfe` 包含两组四角色材料。按各自清单所在目录检查 Git blob，初次 17/17、整改 47/47 匹配。
- [#16](https://github.com/k0mondor/SE-Testing-Lab/pull/16) 的 `f187f36` 含 12 月 15 日四角色复核。以仓库根解析 [12 月 14 日清单](https://github.com/Xx0xX17/SE-Testing-Lab/blob/f187f360ba9e74e6d6503a1779887777c29cd674/records/sprint-1/T1-a/20261214-local/SHA256SUMS.txt)，按 Git blob 原始字节计算 SHA-256，运行目录内 49 项都匹配，全部路径合计 66/73 匹配。`agent-team/start.sh` 在该提交缺失。`agent-team/README.md`、`tests/baseline/README.md`、`tests/baseline/run_offline.py`、`tests/e2e/README.md`、`tests/e2e/cases.json`、`tests/e2e/cases.md` 共 6 项摘要不同。请作者保留历史清单并注明对应快照或补交新清单。该差异不改变已核对的运行输出。

[运行索引](../../README.md)列出各作者的提交及会话。当前补测使用命令采集，未新增 DSH 会话或代签人工审查。[命令和输出](evidence/commands.md)已脱敏，原件存本地 `raw/`。附 [SHA-256 清单](evidence/SHA256SUMS.txt)。后续对正式 main、真实工程师账号、拒绝链路与 U1-b 页面共同复验。
