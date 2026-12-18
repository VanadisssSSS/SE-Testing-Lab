# E1-c · 控制台 API 前缀和启动顺序

2026-12-18，5 号 VanadisssSSS。基线 [main `c049f1f`](https://github.com/k0mondor/SE-Testing-Lab/commit/c049f1fa7b187125f7f9f1f9151f46c0272ac376)，跟踪 [#28](https://github.com/k0mondor/SE-Testing-Lab/issues/28)、[#29](https://github.com/k0mondor/SE-Testing-Lab/issues/29) 和 [#13](https://github.com/k0mondor/SE-Testing-Lab/issues/13)。本地改动限部署配置、启动入口、测试、指南与运行归档。未修改前端或后端业务实现。

## #28 已复现误跳转

从 Git 对象读取基线的配置解析、请求、初始化状态和路由守卫代码，在独立 Chrome 上下文中访问登录路由。用 Docker Compose CLI 解析原始与修复后的配置，不读取本机 console 的 .env 文件。测试使用真实 Vite 代理、Axios、Vue Router 和 Pinia，用简化的请求适配层、未登录状态和本机 HTTP 服务代替平台外壳与真实 Core。未挂载完整控制台视图。

| 配置与模拟状态 | 浏览器请求 | HTTP 与响应类型 | 接口命中 | 最终路由 |
|---|---|---|---:|---|
| 原配置，READY | /noauth/setup/state | 200 text/html | 0 | /auth/setup，误跳转 |
| 补 /api，READY | /api/noauth/setup/state | 200 application/json | 1 | /auth/login |
| 补 /api，ACCOUNT_REQUIRED | /api/noauth/setup/state | 200 application/json | 1 | /auth/setup |

[浏览器输出](evidence/commands.md#browser)说明无前缀时请求没有到达状态接口。修复明确设置 `VITE_GLOB_API_URL=/api`，保留容器内目标 `http://core:28280`。两种路由分支均符合预期。真实账号登录与首次建号待实机验证。

## #29 启动对照

在临时副本里只替换宿主端口，模拟 Docker 启动信号，用两个真实回环 HTTP 服务模拟直连和反向代理。自观察到 Core 启动起，前 1.6 秒返回 503，之后返回 200 READY。观察器每约 100 毫秒依次采样两端。下表为[最终一轮](evidence/commands.md#comparison-final)的观测时间，单位为毫秒。

| 启动方式 | 控制台启动 | 直连首次 READY | 代理首次 READY | 代理未就绪采样数 |
|---|---:|---:|---:|---:|
| 同时启动 | 14 | 1743 | 1618 | 14 |
| 等待 Core 后启动 | 2163 | 1655 | 2166 | 0 |

首次采样时间受轮询先后影响。旧版代理先于直连观察到 READY，是两次采样之间跨过了模拟就绪时刻。新版启动脚本的独立轮询收到两次 503，第三次确认 Core 就绪，启动 console 后首次代理检查成功。该对照只验证顺序和重试。没有复现真实容器中 Core 已就绪而代理仍挂起的根因，也不能把这些时间当作正式恢复指标。

[部署指南](../../../../deploy/README.md#保留数据卷的恢复步骤)已给出代理单独恢复和对照步骤。脚本限制每阶段等待时间，拒绝 HTML、未知状态和不一致的结果。PowerShell 默认忽略大小写，新增检查要求 JSON 键精确为小写 `status`，与浏览器一致。

## 测试与未验收项

- Windows 11、PowerShell 7.7.0、Docker Compose 5.8.1、Node 24.15.0、Chrome 159、Vite 8.2.2。部署 [25 项通过](evidence/commands.md#deploy-final)，含新增 8 项。[采集回归 4 项通过](evidence/commands.md#capture)。首次失败和重跑单独保留，不累加计数。
- 本机可用内存约 1.3–1.5 GiB，Docker Desktop 未启动。未操作原有容器或数据卷。未核对真实账号、保卷复跑、固定算例和网关扩展仓库 TLS 同步日志。由 #13、#28、#29 继续跟踪。关联 [#30](https://github.com/k0mondor/SE-Testing-Lab/issues/30) 的停服网络类型、请求耗时与重试仍需实测，不预设应为 503 或 504。
- [组员文件核对](evidence/commands.md#manifests)按 #16 的仓库根目录和 #27 的报告目录分别解析。#16 `d92c279` 的历史清单为 64/73，缺 1 项、8 项摘要不同。#27 `8f13a3b` 的复测清单为 31/32，缺少 `dsh/tester/test-output.log`。请原作者说明快照或补充脱敏材料。#18 `050fc32` 的 Dockerfile 和 requirements.txt 与基线相同，业务源码有变化，未复跑倍率镜像。
- 使用 records/capture.py 留存本地原始输出。未新增 DSH 会话，未作人工审查声明。[复现与命令记录](evidence/commands.md) · [校验清单](evidence/SHA256SUMS.txt)
