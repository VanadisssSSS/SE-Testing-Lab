# E1-c · Kafka 数据保护与单副本核对

2026-12-15，5 号 VanadisssSSS。[#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13) 跟踪 [#14 复审](https://github.com/k0mondor/SE-Testing-Lab/pull/14#pullrequestreview-6353922080)后续事项。基线为已合并的 [`541fa5d`](https://github.com/k0mondor/SE-Testing-Lab/commit/541fa5d5c0e516c2420b85a837587988b966aa1a)。本次只更新文档和归档。

## 只读结果

Windows 11、Docker Desktop Linux 引擎、本机 `sconnect_net`、Apache Kafka 3.9.0。23:15（北京时间）首次采样。预期每个节点使用独立数据卷，每个分区有主副本，实际同步集合等于配置副本集合。

| 节点 | 挂载到 /var/lib/kafka/data 的卷 | 内存用量 / 上限 | 只存于该节点的分区数 |
|---|---|---:|---:|
| kafka-1 | `sconnect_kafkadata1` | 467.6 MiB / 1 GiB | 87 |
| kafka-2 | `sconnect_kafkadata2` | 503.2 MiB / 1 GiB | 76 |
| kafka-3 | `sconnect_kafkadata3` | 539.4 MiB / 1 GiB | 100 |

[存储检查](evidence/commands.md#storage)确认三个节点的日志目录内均有元数据，未发现旧路径的新增或修改标记。三者重启次数和内存终止计数均为 0。默认项目有 6 个带项目标签的卷，开发项目与旧项目未发现带对应标签的容器、卷或网络。检查范围限本机当前 Docker 上下文。

通过 kafka-1 [查询分区](evidence/commands.md#replicas)，再通过 kafka-2 [用另一种方法复核](evidence/commands.md#crosscheck)。两次均统计 219 个主题、313 个分区。263 个分区仅有 1 个副本，50 个分区有 3 个副本。未发现缺少主副本或同步集合不匹配。

## 对故障实验的影响

[Kafka 按分区复制](https://kafka.apache.org/39/design/design/)。以本次分布为例，若 kafka-3 单独离线，100 个分区将没有在线副本。当前副本全部同步也不能排除该风险。以上为元数据推算，未实施故障注入，也不能据此推断受影响的用户数、业务请求数或永久数据损失。

后续 REC 和 HA 实验应在隔离环境先重新采样，分别记录单副本与多副本组的可用分区数、写入确认、消费连续性及恢复时间。恢复后按消息标识核对遗漏、重复和顺序。单独记录仿真与历史查询的业务结果，确认它们是否依赖受影响分区。保留原分布，不把[三副本临时主题的收发结果](../20261214-kafka/report.md)外推到其余主题。

## 数据保护范围和证据

检查 [PowerShell 入口](../../../../app/script/xinfra.ps1)与 [Bash 入口](../../../../app/script/xinfra.sh)的执行顺序。普通 up/down 调用旧日志检查，reset 的删卷步骤和旧项目接管发生在该保护范围之外。直接使用 Compose 也不调用脚本检查。操作差异和迁移前检查见[部署指南](../../../../deploy/README.md#数据保护范围)。

[文档示例](evidence/commands.md#guide)通过语法检查，已核对资源清单。[部署回归](evidence/commands.md#unit)通过 17 项，其中旧数据保护异常分支使用模拟命令。未执行重置、旧项目接管、删卷、停机或副本调整。未测试持续负载和实际切换。

使用 `records/capture.py` 记录命令，原始文件留在本地 `raw/`。共享输出已去除本机路径，未导出主题名、消息或凭据。见[校验清单](evidence/SHA256SUMS.txt)。本次使用命令证据，未新增 DSH 会话。真实账号和页面联调仍由 #13 跟踪。
