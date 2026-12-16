# E1-c · 前后端候选版本核对

2026-12-16，5 号 VanadisssSSS。按 [#19 复审](https://github.com/k0mondor/SE-Testing-Lab/pull/19#pullrequestreview-6354643791)继续跟踪 [#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13)。本轮核对新收到的前端材料、候选版本接口与现有部署回归。正式业务验收仍待完成。

## 核对对象

| 来源 | 本轮取用范围 |
|---|---|
| [main 7f7aeaa](https://github.com/k0mondor/SE-Testing-Lab/commit/7f7aeaa8d511acfe3ab29e8a9af65a2a71328405) | 契约检查、部署、采集脚本和回归测试 |
| [后端 #10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) · [4d69ddc](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/docs/backend-sprint1.md) | application 和 common/data 的 Java 主源码，另按定向验证脚本抽取两份测试类和 POM |
| [前端 #21](https://github.com/k0mondor/SE-Testing-Lab/pull/21) · [fc26ec5](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/fc26ec5d151eb389521950858e72d810f9632d27/records/sprint-1/U1-b/README.md) | 控制台 src、tests、应用包声明和 U1-a 预览工程 |

主机使用 Windows 11、Python 3.13.5、Node.js 24.15.0。通过 Git 读取指定目录，在独立目录按原路径放置源码。未把候选改动写入主分支或修改业务代码。[输入校验](evidence/commands.md#inventory-r2)覆盖 3,401 份文件，另核对了定向测试用的两个 Java 测试文件与 POM。`git merge-tree --write-tree` 试合并 #10 与 #21 成功，两个分支共同修改的 `authority.ts` 和 `store/auth.ts` 在结果中均与 #21 一致。该检查不改变远端分支。

## 本机结果

按最后一次完整执行统计，下表合计 **60 项通过**。首次使用 #10 的 `2f7cdfe` 运行的 21 项检查留在本地，#10 更新后用 `4d69ddc` 重跑，未重复计数。

| 检查 | 结果 | 核对范围 |
|---|---:|---|
| [接口契约](evidence/commands.md#api-r2) | 10/10 | 静态核对控制器、控制台调用及生成的路由声明 |
| [页面契约](evidence/commands.md#ui-r2) | 6/6 | 页面导入、路由与翻译键 |
| [请求适配](evidence/commands.md#request-r2) | 5/5 | 固定算例参数、响应校验、异常、超时与取消，使用模拟客户端 |
| [浏览器预览](evidence/commands.md#preview-repeat) | 6/6 | 页面预览、重复提交、清空、错误提示、键盘和窄屏，使用模拟响应 |
| [Java 定向回归](evidence/commands.md#focused) | 12/12 | 控制器 9 项、客户端 3 项，包含空白 caseId 返回 400、延迟正文映射 504，使用本机 HTTP 测试服务 |
| [部署回归](evidence/commands.md#deploy-repeat) | 17/17 | 部署配置、保护逻辑和算例结果检查 |
| [采集工具](evidence/commands.md#capture) | 4/4 | 防止覆盖、启动失败、非零退出、超时保留输出 |

为验证 **5 秒总时限**，直接编译 #10 的 `SimulationClient.java`，用 2 秒连接时限、5 秒请求时限访问本机回环地址。先完成一次 HTTP 200 预热，再让测试服务立即发出响应头和首字节，等待 7.5 秒后才发送剩余正文。服务端在第 2 毫秒刷新首字节，客户端在第 5,001 毫秒抛出 `HttpTimeoutException`。共收到两次请求，含一次预热。此项验证客户端等待上限，单列在 60 项之外。[命令与输出](evidence/commands.md#deadline)

## 组员材料

- 2 号的[第二轮修订](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/records/sprint-1/B1/20261216-review-r2/README.md)含 [3 项失败记录](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/records/sprint-1/B1/20261216-review-r2/red-r2.txt)、[12 项定向回归](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/records/sprint-1/B1/20261216-review-r2/focused-green-r2.txt)、[18 项应用测试](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/records/sprint-1/B1/20261216-review-r2/application-tests-green-r2.txt)及[四角色记录](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/records/sprint-1/B1/20261216-review-r2/dsh/REPORT.md)。新清单 29/29 匹配。其中本机独立复跑了 12 项 Java 定向测试。
- 3 号的[首轮记录](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/fc26ec5d151eb389521950858e72d810f9632d27/records/sprint-1/U1-b/20261215-g0/report.md)和[提交前记录](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/fc26ec5d151eb389521950858e72d810f9632d27/records/sprint-1/U1-b/20261216-submit/report.md)清单分别匹配 12/12 与 9/9。[浏览器输出](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/fc26ec5d151eb389521950858e72d810f9632d27/records/sprint-1/U1-b/20261216-submit/evidence/live-browser.txt)记录工程师两次成功、编号不同及同浏览器切换租户管理员后入口隐藏、旧结果清空。[接口记录](https://github.com/Nostalgia-cy/SE-Testing-Lab/blob/fc26ec5d151eb389521950858e72d810f9632d27/records/sprint-1/U1-b/20261216-submit/evidence/live-api.txt)有 44 条 PASS。该轮用的是 #10 的 `2f7cdfe`，尚未覆盖新修订。
- 4 号 [#16](https://github.com/k0mondor/SE-Testing-Lab/pull/16) 的 `f187f36` 清单仍为 66/73，1 项缺失、6 项摘要不同。[差异列表](evidence/commands.md#inventory-r2)与[前一轮](../20261215-g0/report.md#组员归档核对)一致。

## 限制与复验条件

本机最初可用内存不足 1 GiB。恢复 Docker 引擎后，三个已停止 Kafka 容器的退出码均为 255，OOMKilled 均为 false。单凭此信息无法判断具体停机原因。为避免内存压力，本轮未启动全栈。确认没有运行中的容器后已关闭本次启动的 Docker Desktop，未重置、删卷或更改副本。

[#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13) 保持开放。下一轮在同一部署上固定后端、前端和仿真版本，以真实测试账号复核工程师两次运行、结果精度、权限切换与页面重试，并分别验证纯空白输入和完整响应超时。继续按[存储基线](../20261215-storage/report.md)区分单副本与多副本、进程重启与实际切换。本轮只用测试服务模拟延迟，未进行持续负载、容器故障或业务切换测试。

使用 `records/capture.py` 记录命令，原始双路输出在本机 `raw/`。首次部署、预览和测试辅助程序编译问题均见[首轮执行记录](evidence/commands.md#attempts)。本轮为现有候选验证与归档，未新增 DSH 会话。[校验清单](evidence/SHA256SUMS.txt)
