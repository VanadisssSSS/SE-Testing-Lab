# U1-a 独立预览补审查运行记录

2026 年 12 月 14 日北京时间 19:02 开始。同学 3 · [Issue #5](https://github.com/k0mondor/SE-Testing-Lab/issues/5) · [PR #6](https://github.com/k0mondor/SE-Testing-Lab/pull/6)。基于 PR 原提交 `623016a`，工作区已加入独立预览配置。DSH 0.2.2-rc.5 使用课程工作区的角色配置和 DeepSeek V4.1 Flash。测试环境为 macOS、Node 24.12.0、Playwright 1.66.0 与 Chromium 160。

本次运行对应 PR 的审查补件。测试先复现继承外部 `PLAYWRIGHT_BASE_URL` 时浏览器跑偏的问题，开发修复独立预览地址后，测试用同一条命令复测。此前的固定算例原型验证见 [U1-a 验证记录](../README.md)。

## 实际分工与交接

| 角色及可见会话 | DSH 预设 | 交接及交付 |
| --- | --- | --- |
| [项目经理](evidence/project-manager.md) | `project-manager` | 依次安排需求、测试复现、开发修复与回归，核对交付和测试指纹后收尾 |
| [需求分析师](evidence/requirements-analyst.md) | `requirements-analyst` | 确认独立预览固定使用本机 4181、共享测试保留其他环境的配置方式，交接红绿测试验收条件 |
| [开发工程师](evidence/developer.md) | `developer` | 收到红测结果后修正独立 Playwright 配置，让浏览器使用项目自己的预览地址 |
| [测试工程师](evidence/test-engineer.md) | `test-engineer` | 修复前后执行相同命令，交接实际退出码及输出 |

[实际会话 ID 与父子关系](evidence/session-headers.json)对照了本机 DSH 的持久化会话头。四份 Markdown 均来自 DSH 的可见会话导出。共享副本已脱敏本机路径，原始全量 ZIP 留在本机受控目录。按 [SHA-256 清单](evidence/SHA256SUMS.txt)校验共享材料。

## 测试及交付

测试工程师在 `records/sprint-1/U1-a/preview` 设置一个与独立预览冲突的基址。用 `PLAYWRIGHT_BASE_URL=http://127.0.0.1:1 npm run verify` 检查配置能否保证浏览器始终访问自己的本机预览。

| 执行 | 退出码 | 实际结果 |
| --- | --- | --- |
| DSH 修复前 | 1 | 类型检查和构建完成。6 项浏览器测试均错误访问端口 1，Chromium 返回 `ERR_UNSAFE_PORT`。[stdout](evidence/01-red.stdout.txt) · [stderr](evidence/01-red.stderr.txt) |
| DSH 修复后 | 0 | 同一命令下类型检查、构建和 6 项浏览器测试通过。[stdout](evidence/02-green.stdout.txt) · [stderr](evidence/02-green.stderr.txt) |
| 独立复核 | 0 | 重新按锁文件安装，并以同一冲突基址复跑。类型检查、构建和 6 项浏览器测试通过。[复核输出](evidence/independent-verify.txt) |

[runner 事件](evidence/runner-events.jsonl)保留红绿执行、确认原因、交接及三角色交付。runner 最终状态为 `ready-for-human`。完整 SConnect 构建、真实 core 权限与端到端联调属于 U1-b。
