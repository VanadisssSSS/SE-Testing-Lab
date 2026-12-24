# U3-70-LATE-RESPONSE-RECHECK · 新版 runner 回归模式独立复验

**结论：新版 runner 的显式回归模式解决了 #73 的归档缺口。** 同一条冻结命令在真实页面/Core 上只跑 1 次回归即通过；`Mode: regression`、`stage=ready-for-human`、`finalized=true`，三个角色交付经 runner 哈希校验。页面结果仍为正常 3/3、乱序 3/3，未改产品、未制造 RED、不计入 TDD。

- 任务：Issue #70 的组长补充验收（PR #73 评论）；**只补一次独立回归验收**，不改产品、不重做负控；旧目录 `records/sprint-3/U3/late-response/` 保留不变。
- 本轮操作人：同学3（前端），当前 DSH 项目经理会话 `session-ec81a576-6b54-48eb-a4cf-84ec13a4c267`，模型 `deepseek-flash`。使用本地 runner 复验，未新派子 Agent、未新增/自费 API 额度；复用原四角色产物（逐一核对 `agentPreset`，见 [preset-check.txt](preset-check.txt) 与 [environment.md](environment.md)）。
- 版本与分支：团队 main `934acf83b40859108eea67e323ec23af92665ae8`（PR #75 合并提交）；本轮分支 `test/70-late-response-recheck`。旧记录基于 `77d23d4`。
- 测试命令：`node app/script/test/ui/simulation-history-late-response.mjs`（原冻结脚本未改，SHA-256 `d980c3e7…`）；`--tests app/script/test/ui`；`U3_EVIDENCE_DIR=records/sprint-3/U3/late-response-recheck/observations`。环境变量指向仓库外的私有账号、Playwright 与 Chromium，未复制入库。

## 对照表：旧 #73 vs 本轮复验

| 类别 | 指标 | 原 #73（旧 runner，`77d23d4`） | 本轮（#75 后，`934acf8`） |
| --- | --- | --- | --- |
| 页面结果 | 正常对照通过数 | 3/3 | **3/3** |
| 页面结果 | 乱序通过数 | 3/3 | **3/3** |
| 页面结果 | A 已取消 | 3 | **3** |
| 页面结果 | A 返回但被忽略 | 0 | **0** |
| 页面结果 | A 覆盖 B | 0 | **0** |
| 页面结果 | 时序未制造成功（未验证） | 0 | **0** |
| 框架收尾 | runner 模式 | 旧流程（无 `mode` 字段，TDD 默认） | **`regression`（显式回归，非 TDD）** |
| 框架收尾 | 实际终态 | `stage=requirements`（页面通过但红灯通道不适用，停在交付前） | **`stage=ready-for-human`、`finalized=true`** |
| 框架收尾 | 运行 / 修复轮次 | `runs=0`、`retries=0`，未交付/未 finalize | **`runs=1`、`retries=0`** |
| 框架收尾 | 三角色交付 | 无（`deliver`/`finalize` 未达成） | **requirements 1、tester 4、developer 2 个文件，哈希校验通过** |
| 框架收尾 | 与 TDD 的关系 | 页面直接通过，不制造红灯 | **不产生 red/confirm-red/green/retry，不计入 TDD** |
| 页面/产品 | 生产代码、测试断言、数据 | 未改生产代码 | **未改生产代码/冻结脚本，复用同账号 A/B** |

框架结论：旧流程因无真实红灯停在 `requirements`；新流程用同一命令一次通过回归门禁并完成三角色交付与 `finalize`，说明归档问题已解决。页面结论与旧记录一致：A 请求在 B 点击后以 `net::ERR_ABORTED` 取消，最终 DOM 保持 B，A 覆盖 B 为 0。两类结论分开记录，不把框架通过当作新的 TDD 开发，也不把页面通过当作测试充分性证明。

## 本轮执行与终态

```bash
python3 agent-team/evidence_runner.py init --mode regression --workspace . --tests app/script/test/ui \
  --evidence records/sprint-3/U3/late-response-recheck/run \
  --command node app/script/test/ui/simulation-history-late-response.mjs
python3 agent-team/evidence_runner.py requirements \
  --evidence records/sprint-3/U3/late-response-recheck/run \
  --note "同账号 A 后选 B，最终 DOM 保持 B，正常乱序各三次"
python3 agent-team/evidence_runner.py regression --evidence records/sprint-3/U3/late-response-recheck/run
# finalize 前依次 deliver --role requirements / tester / developer（清单见 run/manifests/ 的脱敏副本）
python3 agent-team/evidence_runner.py finalize --evidence records/sprint-3/U3/late-response-recheck/run
```

实际 `state.json` 关键字段：`mode=regression`、`stage=ready-for-human`、`finalized=true`、`runs=1`、`retries=0`、`deliveries={requirements:1,tester:4,developer:2}`。冻结测试目录 4 个文件的指纹在回归前后一致。回归命令 `exit 0`、耗时 `16.273 s`、`stderr` 为空、无超时/启动错误/拒绝事件。

## 交付证据（脱敏）

| 文件 | 内容 |
| --- | --- |
| [run/state.json](run/state.json) · [run/events.jsonl](run/events.jsonl) · [run/report.md](run/report.md) | Mode/阶段/最终状态、事件顺序（init → requirements → regression → 3 次 delivery → finalized）、三角色哈希 |
| [run/01-regression.stdout.txt](run/01-regression.stdout.txt) · [run/01-regression.stderr.txt](run/01-regression.stderr.txt) | 本轮冻结命令的原始两路输出（退出码 0；stderr 为空文件） |
| [observations/observations.json](observations/observations.json) · [normal.png](observations/normal.png) · [out-of-order.png](observations/out-of-order.png) | 本轮 6 轮 DOM/网络时序与 2 张脱敏截图（只截历史 Card；不覆盖旧目录） |
| [run/manifests/](run/manifests/) | 三角色交付清单的脱敏副本（原清单只存本机临时位置；`$WORKSPACE` 为路径占位符） |
| [preset-check.txt](preset-check.txt) · [environment.md](environment.md) | 原四角色实际 `agentPreset` 逐一核对结果、操作人、版本、复用范围 |
| 原记录（只引用、不修改） | [requirements.md](../late-response/requirements.md)（原需求/F1-F8/四类判定）· [冻结脚本](../../../../app/script/test/ui/simulation-history-late-response.mjs) · [developer.md](../late-response/developer.md)（原开发核查）· [负控夹具](../late-response/fixture/README.md)（本轮不重做，不计真实统计）· [四角色会话](../late-response/sessions/session-index.json) · [原交接](../late-response/handoffs/) |

复用范围：requirements 角色只复用原 `requirements.md`；tester 角色复用原冻结脚本 + 本轮新观测（6 轮、截图）；developer 角色复用原 `developer.md` 与原负控 `check-output.txt`（不重跑、不纳入真实页面统计）；原 DSH 四角色导出与交接原样引用，不复制旧原始输出。`preset-check.txt` 显示 requirements=`requirements-analyst`、developer=`developer`、tester=`test-engineer`、主会话=`project-manager`，均来自旧会话头/选择事件。

脱敏说明：`finalize` 后仅为提交副本把 workspace 绝对路径替换为 `$WORKSPACE`（含 state/events/manifests），未改 `mode`、`stage`、`finalized`、交付哈希或测试指纹；已用最终文件字节复核交付哈希全部一致、冻结测试哈希一致。账号文件、令牌、本机绝对路径均不在本目录；截图与旧 #73 图片字节一致（同一 A/B 稳定态）。

## 未验证与限制

- 本轮只做组长要求的**一次**回归验收，未重复多跑；`A 返回但被忽略` 真实网络下仍为 0，A 已在传输层取消，未声称命中守卫分支。
- 只验证同账号、同页既有双节点 A/三节点 B；不覆盖换号、超时/重试、分页/刷新、失败记录、并发双击、多标签页、服务端停止计算；不独立复算潮流。
- 页面为既有容器（未重建/重启）；框架结果只证明 runner 回归门禁、交付校验与最终状态可用，不代表测试用例充分或产品无其他缺陷；旧目录未修改。
