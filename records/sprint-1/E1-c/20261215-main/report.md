# E1-c · 正式仿真服务复建及 S1-b 归档

2026-12-15，同学 5（VanadisssSSS），Sprint 1。[#12](https://github.com/k0mondor/SE-Testing-Lab/pull/12) 合并后，按 [#14 评审](https://github.com/k0mondor/SE-Testing-Lab/pull/14#issuecomment-7726816840)从默认目录构建并复跑。关联 [#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13)。

**结论**　正式仿真镜像在内部网络启动并通过数值和错误码核对。R07 的容器检查已完成。真实账号经页面调用正式 core 业务接口仍待验收。

## 版本和环境

- [main 的 c27f9ad](https://github.com/k0mondor/SE-Testing-Lab/commit/c27f9ad98a9a2b9a8c76a9cb32fc1770f7942616) 与 #12 的 `185b0fc` 具有相同 Git 树。5 号在合入 main 的 PR 分支 `01f57e9d3148544207701ef80ac7019c584ee838` 采集本轮结果。代码与工作区状态见[命令记录](evidence/commands.md)。
- Windows 11、PowerShell 7、Docker Desktop Linux 引擎，20 个逻辑 CPU，7.618 GiB 引擎内存。清除 SC_SIMULATION_CONTEXT 和 SC_SIMULATION_IMAGE 进程变量，使用 [simulation](../../../../app/deliverable/productservices/simulation/README.md) 的原版 Dockerfile 和依赖。独立检出目录使用空的 core.env 供 Compose 解析，仅重建无数据卷的 simulation。已有 core 和 console 沿用上轮环境。
- [构建](evidence/commands.md#build)使用默认标签 `se-testing-lab/simulation:sprint1`，依赖层命中缓存。四个构建输入与 main 逐字节一致。[启动与复跑](evidence/commands.md#start)检查 pip 依赖、镜像 ID 和进程用户。容器健康，用户为 10001，重复启动后 ID 相同，其余 10 个容器 ID 均不变。

## 验证结果

| 范围 | 实测 |
|---|---|
| [服务模块](evidence/commands.md#service-tests) | 正式镜像中只读挂载 main 的仿真模块，断网独立复跑 2 项算例与 10 项 HTTP 测试，12 项均通过。与作者报告属于同组用例。 |
| [core 容器内 HTTP](evidence/commands.md#internal) | 只接入 sconnect_net，未发布宿主端口。GET /health 返回 200。POST /simulate 固定算例返回 200 并收敛，未知算例返回 404 UNKNOWN_CASE。 |
| [Java 客户端](evidence/commands.md#java) | [#10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) 的 `2f7cdfe` 直接访问正式镜像，固定算例和 404 通过。合成的两种 500 和错误码不匹配的 404 均被拒绝。 |
| [数值与单位](../../../../docs/requirements.md) | 两轮真实求解均得 BUS-SLACK 1 p.u.、BUS-LOAD 0.9991989968543008 p.u.、LINE-1 30.16272930776498%。电压和线路负载率符合 G0 规定的绝对容差。 |
| [应用就绪](evidence/commands.md#ready)与[端口和资源](evidence/commands.md#resources) | 后端与控制台均为 READY。11 个常驻容器运行，已发布端口均为回环绑定。仿真采样 128.5 MiB、CPU 0.01%。Kafka 各占 450.3、507.9、523.7 MiB，三个节点的 oom_kill 和重启计数均为 0。 |
| [集群同步](evidence/commands.md#replication) | 219 个主题，313 个分区，缺主副本及副本不足均为 0，88 个消费组全部稳定。263 个分区只有单副本，另 50 个为三副本。 |
| [部署测试](evidence/commands.md#deploy-tests)及[采集测试](evidence/commands.md#capture-tests) | 分别 17/17 和 4/4 通过。 |

## 归档接收

按 [1 号请求](https://github.com/k0mondor/SE-Testing-Lab/pull/12#issuecomment-7738149646)在[组内索引](../../README.md)登记，直接引用原作者路径。[核对命令](evidence/commands.md#intake)读取 c27f9ad 的 Git blob，避免检出时的换行转换影响校验。

- [12 月 15 日材料](../../S1-b/20261215-g0/README.md)包含 README.md、case.txt、http.txt、docker.txt。四份已接收，新编制的[接收清单](evidence/S1-b.sha256)按仓库根列出路径和 SHA-256。检查了退出码、测试项数、健康状态、响应码和实际结果。
- [四角色可见会话](../../S1-review/20261214-dsh/report.md)均已完成，四份 Markdown 与作者的 sessions/index.json 所列 SHA-256 全部匹配。
- [12 月 14 日清单](../../S1-b/20261214-http/evidence.sha256)列出 17 个 raw 文件。仓库未包含原件，原件由 1 号本地保管。此次仅登记清单，未复算这 17 个文件。

5 号本轮使用 records/capture.py，未新增 DSH 会话。原始输出保留在本地 raw 目录，公开版本见[校验清单](evidence/SHA256SUMS.txt)。本轮没有覆盖全新安装、持续负载、故障切换或真实页面鉴权。下一步结合 B1 与 U1-b 共同复验。
