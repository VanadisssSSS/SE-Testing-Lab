# Sprint 2 运行索引

2026-12-15 首次登记。按 [R09/T09](../../docs/requirements.md) 跟踪负载倍率。当前仅有模块候选和容器内复跑，尚未形成完整业务版本。

| 任务与作者 | 版本和材料 | 状态 |
|---|---|---|
| S2 倍率 · 1 号 Thorns-06 | [#17](https://github.com/k0mondor/SE-Testing-Lab/issues/17) · [PR #18](https://github.com/k0mondor/SE-Testing-Lab/pull/18) · `2ead691` · [模块报告](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/README.md) · [真实传输](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/integration.txt) · [四角色导出](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/sessions/index.json) | 作者报告 16 项通过，Java 客户端直连仿真容器取得 7 个成功和 4 个输入拒绝响应。 |
| E2 候选复跑 · 5 号 | [独立复跑](E2/20261215-factor/report.md) · [校验清单](E2/20261215-factor/SHA256SUMS.txt) | 同组 16 项在隔离容器通过，不重复计入覆盖数。未改动 Sprint 1 运行环境。 |

后续等待支持 `loadFactor` 的 core 控制器、页面与历史记录。再由 2、3、4、5 号在统一版本下分别补充业务、系统与非功能验证。性能指标和高可用方案仍需组长确认。
