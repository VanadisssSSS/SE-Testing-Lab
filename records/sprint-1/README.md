# Sprint 1

## 运行索引

2026-12-15 核对。上游 [`442ba2c`](https://github.com/k0mondor/SE-Testing-Lab/commit/442ba2c18b914f6430c53e465cd13750881fae42) 已合并 #3、#4、#6、#11 和 [G0 v1](https://github.com/k0mondor/SE-Testing-Lab/pull/15)。五位成员均有材料。候选提交、作者报告和 5 号独立复验分别标明，R07 仍待正式版本与真实页面联调。

### 已收到的材料

| 任务与作者 | 版本与来源 | 可核对的证据 | 结果与缺项 |
|---|---|---|---|
| E1-a 独立部署 · 5 号 | [#1](https://github.com/k0mondor/SE-Testing-Lab/issues/1) · [PR #3](https://github.com/k0mondor/SE-Testing-Lab/pull/3) · `5d16658` | [初始复现][local]、[Docker 报告][docker]、[脱敏命令输出][commands]、[校验清单][deploy-sums] | 基础设施复跑、初始化、管理员登录和 7 项部署单测通过。OpenAPI 一致性与 Java 测试环境问题继续跟踪。 |
| E1-b 记录采集 · 5 号 | [#2](https://github.com/k0mondor/SE-Testing-Lab/issues/2) · [PR #4](https://github.com/k0mondor/SE-Testing-Lab/pull/4) · `556c082` | [采集验证](E1-b/20261213-capture/report.md)、[四角色会话与导出](E1-b/20261213-dsh-live/report.md)、[单测输出](E1-b/20261213-dsh-live/evidence/capture-tests.md)、[校验清单](E1-b/20261213-dsh-live/evidence/SHA256SUMS.txt) | 4 项采集单测通过。四角色在合成样例中完成交接、执行与导出。项目开发会话由各作者补交。 |
| S1-a 固定算例 · 1 号 Thorns-06 | [#7](https://github.com/k0mondor/SE-Testing-Lab/issues/7) · [PR #11](https://github.com/k0mondor/SE-Testing-Lab/pull/11) · `1dcec3c` | [算例记录](https://github.com/Thorns-06/SE-Testing-Lab/blob/1dcec3c78480632b5f420b09d15a32a4a88a4165/records/sprint-1/S1-a/20261214-fixed-case/report.md)、[独立参考](https://github.com/Thorns-06/SE-Testing-Lab/blob/1dcec3c78480632b5f420b09d15a32a4a88a4165/records/sprint-1/S1-a/20261214-fixed-case/reference.json) | 2 项测试通过。参考值和绝对容差待 4 号与组长核准。 |
| S1-b 内部服务 · 1 号 | [PR #12](https://github.com/k0mondor/SE-Testing-Lab/pull/12) · `185b0fc` | [G0 复验](https://github.com/Thorns-06/SE-Testing-Lab/blob/185b0fc0947ce5fba9a72294a2bd94ced4c93811/records/sprint-1/S1-b/20261215-g0/README.md)、[HTTP](https://github.com/Thorns-06/SE-Testing-Lab/blob/185b0fc0947ce5fba9a72294a2bd94ced4c93811/records/sprint-1/S1-b/20261215-g0/http.txt)、[Docker](https://github.com/Thorns-06/SE-Testing-Lab/blob/185b0fc0947ce5fba9a72294a2bd94ced4c93811/records/sprint-1/S1-b/20261215-g0/docker.txt)、[四角色复验](https://github.com/Thorns-06/SE-Testing-Lab/blob/185b0fc0947ce5fba9a72294a2bd94ced4c93811/records/sprint-1/S1-review/20261214-dsh/report.md) | 作者报告 2 项算例、10 项 HTTP 测试通过。5 号核对四个构建文件与 `e76c589` 一致，新镜像验证见 E1-c。 |
| B1-a / B1-b · 2 号 ruochen30-wq | [#8](https://github.com/k0mondor/SE-Testing-Lab/issues/8) · [PR #10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) · `2f7cdfe` | [G0 回归](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/2f7cdfe368a1352e9077ada59e75497d8afd0244/records/sprint-1/B1/20261215-pr-followup/README.md)、[真实权限与算例](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/2f7cdfe368a1352e9077ada59e75497d8afd0244/records/sprint-1/B1/20261215-pr-followup/http-live-g0.txt)、[第一次四角色](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/2f7cdfe368a1352e9077ada59e75497d8afd0244/records/sprint-1/B1/20261215-dsh/README.md)、[第二次四角色](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/2f7cdfe368a1352e9077ada59e75497d8afd0244/records/sprint-1/B1/20261215-pr-followup/dsh/REPORT.md) | 作者定向 10 项、应用回归 16 项通过，真实账号和故障注入分开验收。两次归档清单分别匹配 17/17 和 47/47。 |
| U1-a 页面原型 · 3 号 Nostalgia-cy | [#5](https://github.com/k0mondor/SE-Testing-Lab/issues/5) · [PR #6](https://github.com/k0mondor/SE-Testing-Lab/pull/6) · `24131fe` | [验证与复跑][ui]、[补件会话](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/20261214-preview-followup/report.md)、[使用说明][usage]、[PPT 提纲][ppt] | 独立预览的类型检查、构建和 6 项浏览器测试通过。已补配置和审查补件的四角色记录，页面仍使用模拟响应。 |
| T1-a 功能基线 · 4 号 Xx0xX17 | [#9](https://github.com/k0mondor/SE-Testing-Lab/issues/9) · [PR #16](https://github.com/k0mondor/SE-Testing-Lab/pull/16) · `f187f36` | [基线报告](https://github.com/Xx0xX17/SE-Testing-Lab/blob/f187f360ba9e74e6d6503a1779887777c29cd674/records/sprint-1/T1-a/20261214-local/report.md)、[清单](https://github.com/Xx0xX17/SE-Testing-Lab/blob/f187f360ba9e74e6d6503a1779887777c29cd674/records/sprint-1/T1-a/20261214-local/SHA256SUMS.txt)、[四角色复核](https://github.com/Xx0xX17/SE-Testing-Lab/blob/f187f360ba9e74e6d6503a1779887777c29cd674/records/sprint-1/T1-a/20261215-dsh/review.md)、[可见会话](https://github.com/Xx0xX17/SE-Testing-Lab/blob/f187f360ba9e74e6d6503a1779887777c29cd674/records/sprint-1/T1-a/20261215-dsh/session-export.md) | 原版和开发副本静态断言各 23 项，数值检查器 3 项。27 个 BASE、24 个 SIM 与 51 个 FINAL 引用为设计规模。运行目录内 49 项匹配，清单总计 66/73，差异见[复核说明](E1-c/20261215-g0/report.md#组员归档核对)。 |
| E1-c 仿真部署 · 5 号 | [#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13) · [PR #14](https://github.com/k0mondor/SE-Testing-Lab/pull/14) | [首轮与四角色](E1-c/20261214-compose/report.md)、[G0 复验](E1-c/20261215-g0/report.md)、[命令](E1-c/20261215-g0/evidence/commands.md)、[校验清单](E1-c/20261215-g0/evidence/SHA256SUMS.txt) | #12 候选镜像启动和复跑通过，#10 客户端数值及 404 通过。5 号未验证正式账号到页面的完整链路。 |
| E1-c Kafka 复验 · 5 号 | 本地 `6571b22` 加部署改动 | [复验报告](E1-c/20261214-kafka/report.md)、[命令](E1-c/20261214-kafka/evidence/commands.md)、[校验清单](E1-c/20261214-kafka/evidence/SHA256SUMS.txt) | 三节点恢复，三副本临时主题收发通过，313 个分区按配置同步，应用和仿真接口复验通过。263 个分区为单副本。 |

5 号本地采集工作区以 `6571b22` 为基线，提交分支已同步 `442ba2c`。其余成员的结论以所列提交的报告为准。

### 任务与待收材料

| 任务与负责人 | 任务依据 | 首轮待收内容 |
|---|---|---|
| G0 v1 · 组长 | [需求](../../docs/requirements.md)、[架构](../../docs/architecture.md) | #15 已合并。按 R01–R08 逐项补齐集成证据。 |
| B1 集成 · 2 号 | [Issue #8](https://github.com/k0mondor/SE-Testing-Lab/issues/8) | 与前端、部署、系统测试共用同一候选版本，复验真实角色与错误映射。 |
| U1-b 正式页面接入 · 3 号 | [PR #6 反馈](https://github.com/k0mondor/SE-Testing-Lab/pull/6#issuecomment-7694316733) | SConnect 菜单、正式账号权限及真实 core 接口联调。 |
| T1-a / T1-b · 4 号 | [Issue #9](https://github.com/k0mondor/SE-Testing-Lab/issues/9) | 补齐 7 个校验条目的历史版本或新清单，继续正式业务回归和缺陷复测。 |
| E1-c 后续 · 5 号 | [评审](https://github.com/k0mondor/SE-Testing-Lab/pull/14#issuecomment-7726816840) | #12 合并后从 main 复建。结合 B1 与 U1-b 全链路复验 R07，另跟踪持续负载和单副本风险。 |

作者按[采集规范](../README.md)提供提交或 PR、可见的四角色交接记录、命令及两路输出、退出码、运行报告和脱敏副本位置及 SHA-256。缺失项由原作者说明。阶段度量和评审由组长汇总。

[local]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-local/report.md
[docker]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/report.md
[commands]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/evidence/commands.md
[deploy-sums]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/evidence/SHA256SUMS.txt
[ui]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/README.md
[usage]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/usage-draft.md
[ppt]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/ppt-outline.md
