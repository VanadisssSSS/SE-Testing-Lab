# E1-a Docker Desktop 安装后复现

同学 5 · [Issue #1](https://github.com/k0mondor/SE-Testing-Lab/issues/1) · [PR #3](https://github.com/k0mondor/SE-Testing-Lab/pull/3)。运行时基于 `6571b22`，工作区包含部署预检、端口限制和启动流程的本地改动，后整理为 `5d16658`。

## 可核对的运行记录

[脱敏命令与输出](evidence/commands.md)按实际执行时间排列，包含 14 条采集记录。可从[复跑失败](evidence/commands.md#infra-repeat)、[修复后复跑](evidence/commands.md#infra-repeat-fixed)、[登录验证](evidence/commands.md#admin-login)和[部署单测](evidence/commands.md#pr-deploy-unit)直接核对。修复前初始化容器退出码为 0，外层命令退出码为 1。修复后外层退出码为 0。提交前 7 项部署单测通过。

共享副本取自本次 `raw/<命令名>/` 中的 `command.json`、`stdout.txt` 和 `stderr.txt`。工具镜像与数据库初始化仅摘录关键行，其他入选命令保留两路文本。安装包、下载日志、本机凭证和临时验证脚本留在本机。使用 GitHub 的 Raw 下载原文件，按 [SHA-256 清单](evidence/SHA256SUMS.txt)核对，避免编辑器自动转换换行。

## 环境和执行结果

2026-12-13 从 Docker 官方下载 605010864 字节的 Windows 安装包，通过 Authenticode 验签后以当前用户完成安装，安装器退出码为 0。C 盘当时可用约 10 GB，安装参数将 WSL 数据目录指定到 E 盘工作区的 `.docker-desktop-data`，已确认 Docker 创建了该目录。

| 步骤 | 结果 |
|---|---|
| Docker CLI | 版本 29.10.1 |
| Docker Compose | 版本 5.8.1 |
| 启动 Docker Desktop | 启动命令退出码为 0，宿主端进程已出现 |
| 首次 Linux 引擎预检 | 选中 `desktop-linux`，Linux 命名管道尚未建立，预检退出码为 1。宿主日志有 WSL 网络桥的退出记录 |
| 再次启动 | Linux 引擎 29.10.1 已响应，20 个逻辑 CPU，8179593216 字节内存（约 7.6 GiB） |
| 再次预检 | 完整资源查询在 60 秒窗口内未结束。后续 Docker 版本检查返回 `29.10.1 linux`，退出码 0。预检已改用版本接口 |
| Core Compose 配置 | `docker compose -f deploy/compose.core.yml config --quiet` 退出码 0。更新后的部署预检也已通过 |
| 基础设施回环绑定 | Compose 配置及容器运行时都确认 9 处发布端口为 `127.0.0.1` |
| 工具镜像 | `environment.ps1 image` 退出码 0，成功生成 `se-testing-lab/builder:jdk25-node22` |
| 前端依赖 | 默认下载两次超时，使用更长超时的尝试停在两个包。将这两个包从 npm 官方仓库下载到宿主、核对锁文件 SHA-512，再通过容器内临时回环源补齐，其余依赖复用缓存。使用冻结锁文件和 pnpm 11.16.0 完成安装，退出码 0 |
| 后端源码 | `environment.ps1 sync` 退出码 0，已写入专用 Docker 源码卷 |
| 后端构建 | Maven 冷构建超过 25 分钟时仍在运行，保留原日志并继续采集容器退出码。前置任务通过，最终批次在第 36／68 个模块的 `com.azure:azure-core:1.55.3` 下载中遇到 TLS 连接中断，容器实际退出码 1。随后从 Maven Central 官方域名取得相同 JAR 和 POM，核验官方 SHA-256 后从 Azure 模块接续，33 个剩余模块构建通过，退出码 0 |
| 基础设施镜像 | 初次批量下载退出码为 1，PostgreSQL、Redis、Mailpit 已拉取。逐个重试时发现本终端缺少凭证助手的 PATH，修正后 ZooKeeper、Cassandra、Kafka 也通过拉取 |
| 基础设施启动与复跑 | 首次启动成功，8 个基础设施容器运行。修复了 PowerShell 的参数转发。复跑发现 Compose 将 Cassandra 一次性任务正常退出判为等待失败，遂分开等待常驻服务与执行一次性任务。修复后复跑退出码 0，8 个服务保持运行并使用原有数据卷 |
| 控制台 | `docker compose -f deploy/compose.core.yml up -d console` 退出码 0，`http://127.0.0.1:28100/` 返回 HTTP 200 |
| 数据库初始化 | `environment.ps1 initialize` 退出码 0。初始化数据修复工具在内部源码卷处理了一处无效图片编码，安装日志仍有部分 PNG 预览警告 |
| Core 与前后端联通 | `environment.ps1 up` 退出码 0。前两次启动检查发生在 core 预热期间，第三次检查退出码 0。Core 和控制台代理都返回 `ACCOUNT_REQUIRED` |
| 管理员登录 | 使用本机生成的凭证创建初始管理员，未加载可选演示数据。Core 和控制台都返回 `READY`，经控制台代理完成管理员登录及当前用户接口验证，退出码 0 |

各阶段原始证据位于本机 `raw/`，该目录由 Git 忽略。配置阶段见[初始复现记录](../20261213-local/report.md)。本次复现覆盖单机 Docker 中的基础服务、core 和控制台。独立协议网关、边缘端、完整业务回归及非功能测试尚未执行。
