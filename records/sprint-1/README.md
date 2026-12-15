# Sprint 1

## 运行索引

2026-12-14 核对。上游 `main` 为 [6571b22](https://github.com/k0mondor/SE-Testing-Lab/commit/6571b22df72030b6defaa6fe4d2ed2ed72510346)。已登记 1、2、3、5 号的阶段材料。仿真协议仍待 G0 确认，4 号系统测试记录待收集。其余材料以作者提交及组长确认结果为准。

### 已收到的材料

| 任务与作者 | 版本与来源 | 可核对的证据 | 结果与缺项 |
|---|---|---|---|
| E1-a 独立部署 · 5 号 | [#1](https://github.com/k0mondor/SE-Testing-Lab/issues/1) · [PR #3](https://github.com/k0mondor/SE-Testing-Lab/pull/3) · `5d16658` | [初始复现][local]、[Docker 报告][docker]、[脱敏命令输出][commands]、[校验清单][deploy-sums] | 基础设施复跑、初始化、管理员登录和 7 项部署单测通过。OpenAPI 一致性与 Java 测试环境问题继续跟踪。 |
| E1-b 记录采集 · 5 号 | [#2](https://github.com/k0mondor/SE-Testing-Lab/issues/2) · [PR #4](https://github.com/k0mondor/SE-Testing-Lab/pull/4) · `556c082` | [采集验证](E1-b/20261213-capture/report.md)、[四角色会话与导出](E1-b/20261213-dsh-live/report.md)、[单测输出](E1-b/20261213-dsh-live/evidence/capture-tests.md)、[校验清单](E1-b/20261213-dsh-live/evidence/SHA256SUMS.txt) | 4 项采集单测通过。四角色在合成样例中完成交接、执行与导出。项目开发会话由各作者补交。 |
| S1-a 固定算例 · 1 号 Thorns-06 | [#7](https://github.com/k0mondor/SE-Testing-Lab/issues/7) · [PR #11](https://github.com/k0mondor/SE-Testing-Lab/pull/11) · `1dcec3c` | [算例记录](https://github.com/Thorns-06/SE-Testing-Lab/blob/1dcec3c78480632b5f420b09d15a32a4a88a4165/records/sprint-1/S1-a/20261214-fixed-case/report.md)、[独立参考](https://github.com/Thorns-06/SE-Testing-Lab/blob/1dcec3c78480632b5f420b09d15a32a4a88a4165/records/sprint-1/S1-a/20261214-fixed-case/reference.json) | 2 项测试通过。参考值和绝对容差待 4 号与组长核准。 |
| S1-b 内部服务 · 1 号 | [PR #12](https://github.com/k0mondor/SE-Testing-Lab/pull/12) · `e76c589` | [HTTP 与 Docker](https://github.com/Thorns-06/SE-Testing-Lab/blob/e76c589ed5587c8dfde65b47b7426102fc86ecea/records/sprint-1/S1-b/20261214-http/report.md)、[四角色复验](https://github.com/Thorns-06/SE-Testing-Lab/blob/e76c589ed5587c8dfde65b47b7426102fc86ecea/records/sprint-1/S1-review/20261214-dsh/report.md) | 10 项 HTTP 测试通过，容器验证健康、真实求解和未知算例。复跑的 2 项算例测试与 S1-a 为同组。 |
| B1-b 客户端 · 2 号 ruochen30-wq | [#8](https://github.com/k0mondor/SE-Testing-Lab/issues/8) · [PR #10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) · `946f90e` | [客户端记录](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/946f90ed095531eee8159efaaafa048e56225b5f/records/sprint-1/B1-b/20261214-client/README.md) | 作者模拟验证 200、503、超时。首次回环监听受限，重跑通过。DSH 导出与功能红灯记录缺失。真实容器复验见 E1-c。 |
| U1-a 页面原型 · 3 号 Nostalgia-cy | [#5](https://github.com/k0mondor/SE-Testing-Lab/issues/5) · [PR #6](https://github.com/k0mondor/SE-Testing-Lab/pull/6) · `24131fe` | [验证与复跑][ui]、[补件会话](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/20261214-preview-followup/report.md)、[使用说明][usage]、[PPT 提纲][ppt] | 独立预览的类型检查、构建和 6 项浏览器测试通过。已补配置和审查补件的四角色记录，页面仍使用模拟响应。 |
| E1-c 仿真部署 · 5 号 | [#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13) · [PR #14](https://github.com/k0mondor/SE-Testing-Lab/pull/14) · `df67396` | [报告与四角色导出](https://github.com/VanadisssSSS/SE-Testing-Lab/blob/df673963943711e6547f07eecb21275c9e4afcf9/records/sprint-1/E1-c/20261214-compose/report.md)、[命令](https://github.com/VanadisssSSS/SE-Testing-Lab/blob/df673963943711e6547f07eecb21275c9e4afcf9/records/sprint-1/E1-c/20261214-compose/evidence/commands.md)、[校验清单](https://github.com/VanadisssSSS/SE-Testing-Lab/blob/df673963943711e6547f07eecb21275c9e4afcf9/records/sprint-1/E1-c/20261214-compose/evidence/SHA256SUMS.txt) | 容器内部探测两轮通过。#10 客户端独立调用 #12 通过。3 个 Kafka 容器此前因内存不足退出，完整环境待复验。 |

5 号实测基于 `6571b22` 和本地改动。其他作者的测试结论来自对应版本的报告，原始材料保留在作者仓库。E1-c 对真实客户端和服务的检查独立登记。

### 任务与待收材料

| 任务与负责人 | 任务依据 | 首轮待收内容 |
|---|---|---|
| G0 范围与接口 · 组长 | [总体计划](../../docs/team-plan/01-overall-plan.md)、[需求](../../docs/requirements.md)、[架构](../../docs/architecture.md) | 最终算例、字段和单位、错误码、权限矩阵与上下游确认记录。 |
| B1-a / B1-b 后端 · 2 号 | [Issue #8](https://github.com/k0mondor/SE-Testing-Lab/issues/8) | 仿真工程师角色、权限与租户边界、正式 core 路由、配置和错误映射、业务联调记录。 |
| U1-b 正式页面接入 · 3 号 | [PR #6 反馈](https://github.com/k0mondor/SE-Testing-Lab/pull/6#issuecomment-7694316733) | SConnect 菜单、正式账号权限及真实 core 接口联调。 |
| T1-a / T1-b 功能及系统验证 · 4 号 | [Issue #9](https://github.com/k0mondor/SE-Testing-Lab/issues/9) | 五模块基线与缺口、唯一用例 ID、实际执行结果、数值与权限核对、缺陷和复测。 |
| E1-c 后续 · 5 号 | [联调清单](https://github.com/k0mondor/SE-Testing-Lab/issues/7#issuecomment-7697648690) | G0 和 B1 正式配置确认后复测完整业务链路及基础设施。 |

作者按[采集规范](../README.md)提供提交或 PR、可见的四角色交接记录、命令及两路输出、退出码、运行报告和脱敏副本位置及 SHA-256。缺失项由原作者说明。阶段度量和评审由组长汇总。

[local]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-local/report.md
[docker]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/report.md
[commands]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/evidence/commands.md
[deploy-sums]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/evidence/SHA256SUMS.txt
[ui]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/README.md
[usage]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/usage-draft.md
[ppt]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/24131fe7ba967a4b67ab9c6edafbd6f0bf8cb564/records/sprint-1/U1-a/ppt-outline.md
