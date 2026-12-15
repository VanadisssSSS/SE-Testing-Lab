# Kafka 内存故障与仿真环境复验

2026-12-14，同学 5（VanadisssSSS），Sprint 1。关联 [#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13)、[PR #3](https://github.com/k0mondor/SE-Testing-Lab/pull/3) 和 [PR #14](https://github.com/k0mondor/SE-Testing-Lab/pull/14)。这是对[首轮仿真部署记录](../20261214-compose/report.md)的本地补测。

**结果**　三个 Kafka 节点恢复运行，临时主题收发成功，所有分区达到自身配置的副本数。后端、控制台和仿真服务在 Kafka 运行时复验通过。尚未验证持续负载、节点故障切换及正式业务路由。

## 原因与恢复

环境为 Windows 11、Docker Desktop Linux 引擎、20 个逻辑 CPU、7.618 GiB 引擎内存和 `apache/kafka:3.9.0`。仓库基线 `6571b22`，含前期部署、仿真和采集改动。本轮修改 [infra.yml](../../../../app/script/deploy/infra.yml) 与[部署指南](../../../../deploy/README.md)，本地保存复验和索引。

1. 三个旧容器均以 137 退出，Docker 标记 `OOMKilled=true`。[内核事件与镜像默认值](evidence/commands.md#diagnosis)对应三个旧容器的 Java 进程，限制来自各自的内存控制组。每个节点上限为 1 GiB，旧镜像默认 Java 堆初始值与最大值均为 1 GiB，堆外开销缺少余量。
2. 旧容器的数据写入 `/tmp/kafka-logs`，三个已挂载的命名卷为空。保留三份仅限本机的恢复镜像，核对集群编号和节点编号，再按节点将旧目录复制到原卷。启动前逐文件 SHA-256 校验通过，节点 1、2、3 分别为 700、645、765 个文件。此步骤据现场执行输出登记，未归档镜像或业务数据。
3. 保留每节点 1 GiB 上限，设置 `-Xms128m -Xmx384m -XX:ActiveProcessorCount=2`，数据写入挂载点 `/var/lib/kafka/data`。只重建三台 Kafka 实例，保留回环端口 28254–28256、原网络和其他服务。未重置数据库。

## 复验结果

| 检查 | 验收条件 | 实际结果 |
|---|---|---|
| [节点与内存](evidence/commands.md#memory) | 3 个节点运行，新参数生效，没有新的内存终止事件 | 首次归档采样分别为 378.9、441.9 和 578.6 MiB，三个节点的 `oom_kill` 均为 0 |
| [二次采样](evidence/commands.md#recheck) | 容器持续运行，内存低于各自上限 | 启动后约 4 分 45 秒为 380.9、444.6、583.8 MiB，重启次数和 `oom_kill` 均为 0 |
| [写入与读取](evidence/commands.md#message) | 一个独立临时主题，1 个分区、3 个同步副本、`acks=all`，读回相同消息 | 通过，收到 1 条合成消息，清理本轮临时主题 |
| [分区与消费组](evidence/commands.md#replication) | 所有分区都有主副本、无副本不足、临时主题消失 | 219 个主题、313 个分区，缺失主副本和副本不足均为 0，88 个消费组均稳定 |
| [既有副本配置](evidence/commands.md#replica-count) | 按实际配置区分单副本与三副本 | 263 个分区只有 1 份副本，50 个有 3 份。此次未改动已有主题的副本数 |
| [应用就绪](evidence/commands.md#ready)与[仿真接口](evidence/commands.md#simulation) | 控制台和后端均就绪，健康、固定算例、未知算例按预期响应 | 两端均为 READY，core 容器访问仿真服务依次得到 200、200、404，固定算例在参考容差内 |
| [部署测试](evidence/commands.md#deploy-tests) | 全部通过 | 12 项通过 |

## 范围和后续

本次是恢复后的短时检查。采样时 Docker 的 2 GiB 交换空间几乎用满。原故障在启动两小时后出现，需在类似负载下持续观察至少 3 小时，复核各节点的内存事件和副本同步。单副本分区仍存在节点故障导致不可用的风险。完整业务验证需结合 G0 和 B1 的正式配置。

采集使用 `records/capture.py`，原始输出保留在本次运行的 `raw/`。本轮仅有命令证据，未新增 DSH 会话或人工审查结论。供组内核对的[命令和结果](evidence/commands.md)已去除本机路径等信息，附 [SHA-256 清单](evidence/SHA256SUMS.txt)。后续记录见[12 月 15 日 G0 复验](../20261215-g0/report.md)。
