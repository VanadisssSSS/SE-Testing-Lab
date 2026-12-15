# SConnect本地Docker环境

本目录用于课程开发和启动验证。Java25、Maven、Node22和pnpm11.16.0在Docker中运行，本机继续使用其他项目的JDK21。当前启动核心后端、Vue控制台和原版基础服务；没有启动独立协议网关、边缘端或验证高可用。

## 同学首次使用

准备 Git、Docker Desktop（Linux 容器）、Python 3.10+、PowerShell 7（pwsh）。不要求本机装 JDK 25 或 Maven。用 `docker info --format '{{.MemTotal}}'` 查看 Docker 引擎可用的总字节数。Kafka 三节点和 Cassandra 占用较大，启动后用 `docker stats --no-stream` 查看各容器用量和上限。

以下命令均在仓库根目录执行，一步成功后再进行下一步。首次依赖下载和编译可能较久，不保证固定完成时间。

### 0. 检查部署环境

```powershell
pwsh -File deploy/environment.ps1 preflight
```

预检输出 Python、PowerShell、Docker Compose 版本、当前 Docker context 和 Linux 引擎版本。确认 context 指向本机测试引擎。复现和非功能测试另外记录 Docker 的 CPU 与内存分配。找不到 Docker 命令时，安装 Docker Desktop 后打开新终端；找得到命令但连不上服务时，先确认 Docker Desktop 已启动。

脚本优先使用 `python`，找不到时使用 Windows 的 `py -3`。如果终端识别到商店别名或选错 Python，可在 `preflight` 和 `prepare` 中显式指定 `-PythonExecutable 'C:\path\to\python.exe'`。

### 1. 生成本机配置

```powershell
pwsh -File deploy/environment.ps1 prepare
```

需要代理时，例如本机Clash端口7897：

```powershell
pwsh -File deploy/environment.ps1 prepare -ProxyUrl http://127.0.0.1:7897
```

这会生成被Git忽略的app/script/xaccount、deploy/.local/core.env及maven-settings.xml。已有账号和core.env保留，不自动覆盖；密码随机生成，不写到终端。Linux读取的环境文件使用LF。

HTTP代理从容器访问时转换为host.docker.internal，宿主仍用127.0.0.1。Docker Desktop的镜像/容器代理也需按本机配置；镜像拉取认证可能还需要本次命令的-ProxyUrl。代理地址不写入共享Compose。

### 2. 构建工具镜像、安装前端依赖

```powershell
pwsh -File deploy/environment.ps1 image
pwsh -File deploy/environment.ps1 dependencies
```

镜像拉取需要临时代理可在image命令加-ProxyUrl。前端按当前锁文件使用--frozen-lockfile；禁止默认全局升级依赖或关闭校验。当前锁文件是首次启动修复后的版本，无新增包版本，清理了旧的未使用条目和校验信息。

### 3. 同步源码到Linux卷并构建后端

```powershell
pwsh -File deploy/environment.ps1 sync
pwsh -File deploy/environment.ps1 build
```

构建使用deploy_backend-source，避免Windows挂载路径大量小文件I/O。构建顺序为common/util及依赖→connectivity/netty-mqtt→DAO主依赖与测试辅助jar→核心工程；WinSW来自Jenkins公开仓库并注册到本项目Maven缓存。

构建不执行测试，编译成功不能写成测试通过。DAO测试代码需编译以生成真实tests jar。只构建core相关模块，不等于五模块全部构建。

构建结束时repair-widget-images.mjs仅在Linux卷中修复无法解码的IMAGE资源，使用有效占位PNG，保存原文件备份并输出修改清单。已发现dashboards.json一处；不修改meterials或app中的初始化JSON。其余预览警告仍可能存在。

### 4. 启动基础服务并首次初始化

> 已有旧版 Kafka 容器时，先看下方的 [Kafka 升级与内存排查](#kafka-升级与内存排查)。直接运行 `infra` 可能重建容器，丢失旧容器内的消息。

```powershell
pwsh -File deploy/environment.ps1 infra
pwsh -File deploy/environment.ps1 initialize
```

infra调用xinfra.ps1，将本机部署发布的基础设施端口绑定到 `127.0.0.1`，容器内服务仍通过 Docker 网络通信。启动保留已有卷。initialize会检查数据库public schema是否为空；非空即拒绝，不自动重置。安装失败后保留日志和数据库现场，不直接重复执行。

如果首次安装失败，需要保留现场并使用新数据库：在人工确认后调整本地core.env的SPRING_DATASOURCE_URL与INFRA_PG_DB，选择新的CACHE_KEY_PREFIX；再运行infra -Database 新库名创建空库，initialize读取core.env指向的数据库。不要把创建新库误当作已有数据迁移。事件数据库、Cassandra仍复用专用基础设施，不能称为完全隔离的第二套平台。

### 5. 启动与检查

```powershell
pwsh -File deploy/environment.ps1 up
pwsh -File deploy/environment.ps1 check
```

- 控制台：http://127.0.0.1:28100
- 核心API：http://127.0.0.1:28280
- 初始化接口：/api/noauth/setup/state
- ACCOUNT_REQUIRED：在页面创建自己的管理员账号；READY：可登录。

首次前端预热可能较慢；check超时可先看日志，不要反复重建。首次启动验证已确认前后端接口HTTP200，当前用户也已进入首页；完整功能回归尚未完成。

## 已有环境日常使用

旧版 Kafka 首次升级前先检查数据目录。日常重启 Docker 后依次运行 infra、up 和 check，无需再次 initialize。

```powershell
pwsh -File deploy/environment.ps1 infra
pwsh -File deploy/environment.ps1 up
pwsh -File deploy/environment.ps1 check
pwsh -File deploy/environment.ps1 stop
```

stop只停止core/console，保留数据库服务和全部卷。停止基础服务可用原版xinfra.ps1 down，不用reset或down -v。

后端源码当前是内部卷的工作副本，不会随app自动热更新。源码改动后先stop，再sync/build/up。sync为覆盖复制，会保留已删除的旧源文件；发生源码删除、重命名或版本切换时，应建立新构建卷并重新构建，不能把旧卷结果当作干净构建。

### Kafka 升级与内存排查

旧配置挂载了数据卷，但 Kafka 可能把消息和集群元数据写在容器的 `/tmp/kafka-logs`。升级前用以下只读命令检查默认项目的三个节点，已停止的容器也能检查。

```powershell
foreach ($i in 1..3) {
    $node = "sconnect-kafka-$i-1"
    docker inspect -f '{{.Name}} state={{.State.Status}} exit={{.State.ExitCode}} oom={{.State.OOMKilled}}' $node
    docker diff $node | Select-String '/tmp/kafka-logs/meta.properties$'
}
```

若发现旧的 `meta.properties`，先停止写入并停机，保留旧容器，逐节点备份整个日志目录。在核对三个 `cluster.id` 一致、`node.id` 分别为 1、2、3 后，将每份数据连同隐藏文件和权限复制到对应的空卷 `sconnect_kafkadata1` 至 `sconnect_kafkadata3`。目标卷已有文件时先核对来源，不能直接覆盖。迁移前不要执行 `down`、`reset` 或重建容器。PowerShell 和 Bash 的 `xinfra up/down` 检测到旧日志会中止，直接使用 Compose 不具备此保护。确认备份可恢复、逐文件校验完成并保留恢复镜像后，通过 Docker Desktop 仅移除已迁移的三个旧 Kafka 容器，保留卷，再执行 `infra`。

本地配置将日志写入卷挂载点 `/var/lib/kafka/data`。每个容器上限为 1 GiB，Java 堆从 128 MiB 起步，最大 384 MiB，给线程、堆外缓冲区和文件缓存留出空间。若发现退出码 137，结合 `oom=true` 和内核日志判断是否超出内存限制。恢复后检查三个节点是否在运行，并验证副本同步及消息收发。仅检查控制台和核心接口无法判断 Kafka 是否可用。

## 可选的内部仿真服务（E1-c）

先完成本机配置，启动基础设施、core 和控制台。确认 core 已连接 `sconnect_net`。仿真服务沿用该网络，使用容器地址 `http://simulation:8080`，仅镜像内部声明端口。健康检查由镜像提供。

按 [G0 v1](../docs/architecture.md) 的内部协议验证。默认目录为 `app/deliverable/productservices/simulation`。先检查当前分支是否已有 `Dockerfile`、`requirements.txt`、`case.py` 和 `service.py`。文件齐全时清除旧的 `SC_SIMULATION_CONTEXT` 和 `SC_SIMULATION_IMAGE` 进程变量，直接使用下方默认构建命令。

若当前 main 仅含算例，可从仓库根提取 [#12](https://github.com/k0mondor/SE-Testing-Lab/pull/12) 已核对的候选版本。该步骤只写入 Git 忽略的临时目录。合并后应以 main 再次验证。

```powershell
git fetch --no-tags https://github.com/k0mondor/SE-Testing-Lab.git refs/pull/12/head
if ($LASTEXITCODE -or (git rev-parse FETCH_HEAD) -ne '185b0fc0947ce5fba9a72294a2bd94ced4c93811') { throw '请核对 #12 新版本' }
$dir = 'app/deliverable/productservices/simulation'
$stage = '.tmp/s1b-185b0fc'
New-Item -ItemType Directory -Force -Path $stage | Out-Null
git archive --format=tar -o "$stage/source.tar" FETCH_HEAD $dir
if ($LASTEXITCODE) { throw 'S1-b 导出失败' }
tar -xf "$stage/source.tar" -C $stage
if ($LASTEXITCODE) { throw 'S1-b 解包失败' }
$env:SC_SIMULATION_CONTEXT = (Resolve-Path "$stage/$dir").Path
```

从仓库根启动和检查。确保 Docker Compose 支持 `--wait`，core 镜像有 curl。使用本机 Python 3.10+ 执行脚本。

```powershell
$compose = @('-f', 'deploy/compose.core.yml', '-f', 'deploy/compose.simulation.yml')
docker compose @compose up -d --build --no-deps --wait --wait-timeout 100 simulation
python -B deploy/check_simulation.py
```

已有同版镜像时，可设置 `$env:SC_SIMULATION_IMAGE` 为本机镜像标签，把 `--build` 改为 `--no-build`。检查脚本先核对容器、网络和端口，再从运行中的 core 容器发出 `GET /health`、固定算例和未知算例请求。预期依次为 200、200、404，且固定算例收敛、节点电压与线路负载率在 [G0 的绝对容差](../docs/requirements.md) 内。失败时返回非零退出码。脚本末尾记录一次 CPU 和内存采样。

### Java 客户端复核

本地 core 构建卷提供 Jackson 依赖。若已包含 [#10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) 的新版 `SimulationClient.Response`，运行 `pwsh -File deploy/check_client.ps1`。否则可用以下步骤验证候选客户端。

```powershell
git fetch --no-tags https://github.com/k0mondor/SE-Testing-Lab.git refs/pull/10/head
if ($LASTEXITCODE -or (git rev-parse FETCH_HEAD) -ne '2f7cdfe368a1352e9077ada59e75497d8afd0244') { throw '请核对 #10 新版本' }
New-Item -ItemType Directory -Force -Path .tmp/b1-2f7cdfe | Out-Null
git show FETCH_HEAD:app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java | Set-Content -Encoding utf8NoBOM .tmp/b1-2f7cdfe/SimulationClient.java
if ($LASTEXITCODE) { throw '客户端导出失败' }
pwsh -File deploy/check_client.ps1 -ClientSource .tmp/b1-2f7cdfe/SimulationClient.java
```

校验器检查固定算例的 HTTP 200、字段、对象集合及原始精度，未知算例要求 HTTP 404 和 `UNKNOWN_CASE` 同时成立。另用合成响应排除 500 和状态码错配。正式 core 配置为 `simulation.endpoint=http://simulation:8080/simulate`、`simulation.connect-timeout-ms=2000`、`simulation.request-timeout-ms=5000`，均为该客户端所在控制器的默认值。页面通过 core 的 `POST /api/simulation/run` 发起请求，真实账号、角色和页面需要单独验收。查看日志或只停止仿真容器可用下列命令。

```powershell
docker compose @compose logs --tail 50 simulation
docker compose @compose stop simulation
```

## 配置与数据边界

|文件/目录|作用|提交Git|
|---|---|---|
|Dockerfile.build、compose.*.yml|构建、安装器和运行入口|是|
|prepare.py、environment.ps1、build-backend.sh|本地配置和分阶段命令|是|
|repair-widget-images.mjs|启动数据图片修复，有备份|是|
|.local/、app/script/xaccount|本机密码、代理与环境|否|
|Docker卷|源码构建副本、缓存、数据库|否|

现有Compose项目名deploy与基础设施sconnect，网络sconnect_net，端口28100/28280及2825x。每台电脑只运行一套；如要多实例，应同时参数化项目名、卷、网络、数据库和端口，当前脚本不提供这种隔离。

## 验证状态与已知限制

组长机器上已验证核心构建、初始化、前后端状态接口和管理员首页。同学 5 在 Windows 11 独立克隆中完成了核心部署复现，验证了基础服务、数据库初始化、控制台与 core 联通及管理员登录。首次镜像和依赖下载中遇到的超时、认证及恢复步骤见[独立复现记录](../records/sprint-1/E1-a/20261213-docker/report.md)。

基础镜像固定到已验证摘要，pnpm固定版本。本机JDK与全局Maven配置不变。配置不上传秘密；初始化数据修复、失败日志与过程度量需在正式报告中如实说明。

## 配置维护检查

```powershell
python -B -m unittest discover -s deploy/tests -v
```

CI自动执行配置生成器测试和Shell语法检查，不下载镜像、不执行全平台部署；绿色CI不代表冷启动复现或产品测试全部通过。
