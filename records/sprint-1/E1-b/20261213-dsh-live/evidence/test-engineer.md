# 你是本任务的测试工程师，只


> 你是本任务的测试工程师，只处理人工示例：输入 A=1、B=2，预期 A+B=3。请使用 PowerShell 工具精确执行且仅执行一次以下命令（不要改动命令内容）：
>
> Write-Output ('E1B_SYNTHETIC_RESULT=' + (1 + 2))
>
> 约束：不要读取或修改任何文件，不要读取凭证，不要执行其他任何命令，不要发起网络请求。执行后如实回报原始实际输出（stdout 文本）以及是否与预期 E1B_SYNTHETIC_RESULT=3 一致；如果失败或输出不同，也如实说明。完成后直接汇报。
>
> Your final answer is delivered automatically if your parent is still online. Include the result and relevant evidence in that answer; the parent does not receive your full transcript, tool output, or reasoning. If your last action is a message to your parent, the completion notice omits your final answer; include the result and relevant evidence in that message.

<details><summary>1 previous message</summary>

**Tool: `pwsh`**

```json
{
  "command": "Write-Output ('E1B_SYNTHETIC_RESULT=' + (1 + 2))",
  "description": "Run synthetic addition check"
}
```

**Result**

```
E1B_SYNTHETIC_RESULT=3
```

</details>

已按要求执行一次（且仅执行一次）：

- 命令：`Write-Output ('E1B_SYNTHETIC_RESULT=' + (1 + 2))`
- 原始 stdout：`E1B_SYNTHETIC_RESULT=3`
- 退出码：0（无报错输出）
- 预期 `E1B_SYNTHETIC_RESULT=3`，实际与之完全一致 ✅

未读取或修改任何文件，未读取凭证，未执行其他命令，未发起网络请求。原始输出已在工具结果中保留一次，此处仅如实引用，未另存副本。
