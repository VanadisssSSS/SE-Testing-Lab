# S1 四角色 DSH 独立复验

2026-12-14，基线提交 `6571b22`，在成员 1 的本地工作区复验现有 S1-a/S1-b。使用本机已保存的课程模型配置和只读权限。项目经理由无界面主会话承担，三个子会话由绑定课程角色预设的委派工具启动。主进程退出码为 0，四个会话都已结束。

| 角色 | 可见会话记录 | 实际结论 |
|---|---|---|
| 项目经理 | [session-b076fdcd-78c5-4a0e-a867-5cf5b2662c49](sessions/session-b076fdcd-78c5-4a0e-a867-5cf5b2662c49.md) | 主会话负责实际委派与汇总 |
| 需求分析师 | [6aa9ecf2-a717-4a46-bf02-310dc0a30720](sessions/6aa9ecf2-a717-4a46-bf02-310dc0a30720.md) | 核对算例、单位、参考值及容差，标明 G0 和容差仍待确认 |
| 开发工程师 | [73098197-9ef7-4b85-ab50-f96e0fd6b4c5](sessions/73098197-9ef7-4b85-ab50-f96e0fd6b4c5.md) | 审查求解、解析参考、HTTP 和 Docker 入口，未发现实质问题 |
| 测试工程师 | [1cbb5631-6d59-4003-8df7-47844d0506f9](sessions/1cbb5631-6d59-4003-8df7-47844d0506f9.md) | 两条测试命令退出码均为 0，2 项算例测试及 10 项 HTTP 测试通过 |

测试工程师在仓库根目录执行下列命令，Python 3.13.2，`OPENBLAS_NUM_THREADS=1`。命令及其输出保存在该角色的会话记录。

```powershell
.\.tmp\simulation-env\Scripts\python.exe -B -m unittest discover -s app/deliverable/productservices/simulation/tests/case -v
.\.tmp\simulation-env\Scripts\python.exe -B -m unittest discover -s app/deliverable/productservices/simulation/tests/http -v
```

评审后补明了标幺基准、数值验收使用 API 原始值，以及临时错误响应的适用范围，仅调整文档。参考脚本的算例标识由测试核对，容器的命名空间包入口已经过真实 Docker 调用。G0、容差的组内批准和 core 真实联调仍待组长及上下游确认。

先前尝试及失败记录在本地 `raw/`。无界面模式起初未读取保存的课程凭据，恢复存储后曾遇到通用委派工具未绑定角色。最终复验使用分别绑定三种正式角色的委派工具。本次是对已实现成果的独立复验，开发阶段红绿灯保存在 [S1-a](../../S1-a/20261214-fixed-case/report.md) 和 [S1-b](../../S1-b/20261214-http/report.md)。

[会话索引与 SHA-256](sessions/index.json) 对应从实际 DSH 会话提取的可见 Markdown，包含任务、角色交接、工具和结果。归档材料只需共享这里的可见导出。

会话导出校验值按 UTF-8 和 LF 换行计算。
