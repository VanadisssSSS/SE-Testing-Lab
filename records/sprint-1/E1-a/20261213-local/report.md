# E1-a 独立部署复现记录

执行日期为 2026-12-13，执行人为同学 5 工作区。全新克隆使用提交 `6571b22df72030b6defaa6fe4d2ed2ed72510346`，验证时包含本地 `deploy/environment.ps1` 预检及 Python 选择改动。环境为 Windows 11（26100）、PowerShell 7.7.0、Python 3.12.16、WSL 2.7.14.0。预检时未找到 Docker CLI，Docker 资源及镜像缓存状态尚未测得。

| 步骤 | 实际结果 | 证据目录 |
|---|---|---|
| `environment.ps1 prepare -PythonExecutable <Python 3.12>` | 退出码 0，生成本机配置 | `raw/prepare/` |
| `environment.ps1 preflight -PythonExecutable <Python 3.12>` | 退出码 1，Python 检查完成，Docker CLI 缺失 | `raw/preflight/` |
| `python -B -m unittest discover -s deploy/tests -v` | 初轮 4 项通过，覆盖首次配置与重复执行。提交前 7 项通过，新增常驻服务就绪、Cassandra 初始化顺序和失败处理的回归测试 | `raw/deploy-tests/`，提交前复测见 [Docker 复现报告](../20261213-docker/report.md) |
| Shell、PowerShell、Node 语法检查 | `bash -n`、PowerShell Parser、`node --check` 均通过 | 见下方命令 |
| YAML 语法 | CI workflow、两份 deploy Compose 文件和基础设施 Compose 文件均可解析 | 本地 Node YAML 解析，Compose 运行时校验待执行 |
| Git 忽略规则检查 | `core.env`、`maven-settings.xml`、`xaccount` 和 `raw/` 均匹配忽略规则 | `git check-ignore` |
| Docker Desktop 补装 | 前两次下载停滞或超时，直连分段续传成功。签名验证通过，当前用户安装退出码为 0 | [安装后预检](../20261213-docker/report.md) |
| 镜像、依赖、构建、基础服务、初始化、登录 | 本次运行未执行 | 转入[安装后复现记录](../20261213-docker/report.md) |

原始命令输出在本机 `raw/`，各目录含 `command.json`、`stdout.txt` 和 `stderr.txt`。语法检查使用 `bash -n deploy/build-backend.sh`、`node --check deploy/repair-widget-images.mjs` 和 PowerShell Parser。PowerShell 语法检查的 CI 配置随 E1-b 提交。

Docker 可用后按[部署指南](../../../../deploy/README.md)继续，记录 Docker 资源、缓存、实际镜像与构建结果，核对控制台、core 检查接口和管理员登录。将首次部署与已有缓存后的重启分别留档。
