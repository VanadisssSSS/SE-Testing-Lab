# Sprint 1

## 运行索引

2026-12-14 核对。上游 `main` 为 [6571b22](https://github.com/k0mondor/SE-Testing-Lab/commit/6571b22df72030b6defaa6fe4d2ed2ed72510346)。本轮已收到 3 号的页面原型验证记录和 5 号的部署、采集记录。其余材料以作者提交及组长确认结果为准。

### 已收到的材料

| 任务与作者 | 版本与来源 | 可核对的证据 | 结果与缺项 |
|---|---|---|---|
| E1-a 独立部署 · 5 号 | [#1](https://github.com/k0mondor/SE-Testing-Lab/issues/1) · [PR #3](https://github.com/k0mondor/SE-Testing-Lab/pull/3) · `5d16658` | [初始复现][local]、[Docker 报告][docker]、[脱敏命令输出][commands]、[校验清单][deploy-sums] | 基础设施复跑、初始化、管理员登录和 7 项部署单测通过。OpenAPI 一致性与 Java 测试环境问题继续跟踪。 |
| E1-b 记录采集 · 5 号 | [#2](https://github.com/k0mondor/SE-Testing-Lab/issues/2) · [PR #4](https://github.com/k0mondor/SE-Testing-Lab/pull/4) · `556c082` | [采集验证](E1-b/20261213-capture/report.md)、[四角色会话与导出](E1-b/20261213-dsh-live/report.md)、[单测输出](E1-b/20261213-dsh-live/evidence/capture-tests.md)、[校验清单](E1-b/20261213-dsh-live/evidence/SHA256SUMS.txt) | 4 项采集单测通过。四角色在合成样例中完成交接、执行与导出。项目开发会话由各作者补交。 |
| U1-a 页面原型 · 3 号 Nostalgia-cy | [#5](https://github.com/k0mondor/SE-Testing-Lab/issues/5) · [PR #6](https://github.com/k0mondor/SE-Testing-Lab/pull/6) · `623016a` | [验证记录][ui]、[使用说明初稿][usage]、[PPT 提纲][ppt] | 作者与组长确认独立预览类型检查、构建和 6 项 Playwright 测试通过。使用模拟响应。[待补开发会话、导出和独立预览复跑配置](https://github.com/k0mondor/SE-Testing-Lab/pull/6#issuecomment-7694316733)。 |

5 号的测试执行于 `6571b22` 加本地改动的工作区。上表中的提交号对应各 PR 的首版实现。3 号材料直接引用其提交快照，保留原作者和测试范围。

### 任务与待收材料

| 任务与负责人 | 任务依据 | 首轮待收内容 |
|---|---|---|
| G0 范围与接口 · 组长 | [总体计划](../../docs/team-plan/01-overall-plan.md)、[需求](../../docs/requirements.md)、[架构](../../docs/architecture.md) | 最终算例、字段和单位、错误码、权限矩阵与上下游确认记录。 |
| S1-a / S1-b 仿真服务 · 1 号 | [Issue #7](https://github.com/k0mondor/SE-Testing-Lab/issues/7) | 真实算例计算、参考值与容差、模块测试、服务入口、镜像与启动配置。 |
| B1-a / B1-b 后端 · 2 号 | [Issue #8](https://github.com/k0mondor/SE-Testing-Lab/issues/8) | 角色与租户边界测试、core 调用示例、配置键、超时及真实服务验证。 |
| U1-b 正式页面接入 · 3 号 | [PR #6 反馈](https://github.com/k0mondor/SE-Testing-Lab/pull/6#issuecomment-7694316733) | SConnect 菜单、正式账号权限及真实 core 接口联调。 |
| T1-a / T1-b 功能及系统验证 · 4 号 | [Issue #9](https://github.com/k0mondor/SE-Testing-Lab/issues/9) | 五模块基线与缺口、唯一用例 ID、实际执行结果、数值与权限核对、缺陷和复测。 |
| E1-c 仿真部署 · 5 号 | [部署任务书](../../docs/team-plan/06-deployment-evidence.md) | 等 S1-b 镜像、健康检查和 B1-b 配置就绪后，另交内部网络与端到端运行记录。 |

作者按[采集规范](../README.md)提供提交或 PR、可见的四角色交接记录、命令及两路输出、退出码、运行报告和脱敏副本位置及 SHA-256。缺失项由原作者说明。阶段度量和评审由组长汇总。

[local]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-local/report.md
[docker]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/report.md
[commands]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/evidence/commands.md
[deploy-sums]: https://github.com/VanadisssSSS/SE-Testing-Lab/blob/dca952c97b3e48fd62b3545f42851ea497800ad5/records/sprint-1/E1-a/20261213-docker/evidence/SHA256SUMS.txt
[ui]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/623016a21425aaec4fdcb8f015a03d5760010a98/records/sprint-1/U1-a/README.md
[usage]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/623016a21425aaec4fdcb8f015a03d5760010a98/records/sprint-1/U1-a/usage-draft.md
[ppt]: https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/623016a21425aaec4fdcb8f015a03d5760010a98/records/sprint-1/U1-a/ppt-outline.md
