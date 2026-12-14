# E1-b 四角色运行与导出验证

同学 5 · [Issue #2](https://github.com/k0mondor/SE-Testing-Lab/issues/2) · [PR #4](https://github.com/k0mondor/SE-Testing-Lab/pull/4)。独立工作区使用人工输入，验收范围是四角色分工、交接、命令输出和可见会话导出。点开各角色的记录，展开折叠的消息即可查看工具调用。

2026-12-13 上海时间 22:28，使用本机 DSH 0.2.2-rc.5、DeepSeek-V4.1-Flash 和项目经理预设，在独立空白工作区执行一次四角色验证。会话输入为人工样例 `A=1`、`B=2`，预期 `A+B=3`。项目采集工具单测在本机另行执行。

| 角色 | 会话 ID | 核对结果 |
|---|---|---|
| [项目经理](evidence/project-manager.md) | `session-6af802fe-bb46-40a5-9d45-334022ca34ad` | 分别创建三个子智能体，收到回报后给出总结 |
| [需求分析师](evidence/requirements-analyst.md) | `1ae27f87-652b-4e64-aea5-49881d102682` | 给出两条可核对的验收标准 |
| [开发工程师](evidence/developer.md) | `bd373c6b-53bb-4f53-903c-5a150b043ddf` | 确认表达式及结果 `1 + 2 = 3` |
| [测试工程师](evidence/test-engineer.md) | `308b671c-2a88-4978-95cd-858cb6b918b4` | 执行一次 PowerShell 命令，工具实际输出为 `E1B_SYNTHETIC_RESULT=3` |

界面显示三个子智能体均完成。四份可见 Markdown 已去除本机持久化路径。发布前先核对本机 `raw/dsh-visible/SHA256SUMS.txt`，再统一换行和行尾空白。共享文件按[共享副本 SHA-256 清单](evidence/SHA256SUMS.txt)校验，下载时使用 GitHub 的 Raw 文件。原始事件归档保留在本机 DSH 内。

同学 5 另用 `records/capture.py` 记录项目采集工具的单测，初次运行见本机 `raw/local-capture-tests/`，提交前复测见[命令和实际输出](evidence/capture-tests.md)。复测 4 项通过，退出码为 0。真实 SConnect 开发会话、浏览器导出失败及脱敏异常处理仍待另行验证。
