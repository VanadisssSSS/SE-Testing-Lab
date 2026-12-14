# E1-a 部署命令与两路输出

同学 5 在仓库根目录执行，基础提交 `6571b22df72030b6defaa6fe4d2ed2ed72510346`，工作区含未提交改动。时间为 UTC。命令按原参数顺序展示，本机仓库路径和 Python 路径分别替换为 `<repo>` 和 `<python>`。移除终端颜色及行尾空白，统一为 UTF-8 和 LF。

## 执行顺序

| 命令记录 | 开始时间 | 耗时（秒） | 限时（秒） | 退出码 |
|---|---|---:|---:|---:|
| [core-compose-config](#core-compose-config) | 2026-12-13T09:22:26.170230+00:00 | 90.36 | 90 | 0 |
| [preflight-version](#preflight-version) | 2026-12-13T09:23:57.418746+00:00 | 6.688 | 90 | 0 |
| [image](#image) | 2026-12-13T09:24:04.984125+00:00 | 981.531 | 1500 | 0 |
| [sync](#sync) | 2026-12-13T09:48:53.393457+00:00 | 46.718 | 900 | 0 |
| [infra-runtime-ports](#infra-runtime-ports) | 2026-12-13T10:14:06.088337+00:00 | 0.828 | 60 | 0 |
| [infra-repeat](#infra-repeat) | 2026-12-13T10:16:06.630460+00:00 | 58.812 | 150 | 1 |
| [infra-repeat-fixed](#infra-repeat-fixed) | 2026-12-13T10:21:28.063743+00:00 | 71.844 | 180 | 0 |
| [initialize](#initialize) | 2026-12-13T11:23:30.909058+00:00 | 70.516 | 1200 | 0 |
| [up](#up) | 2026-12-13T11:24:42.502565+00:00 | 4.703 | 1200 | 0 |
| [check-1](#check-1) | 2026-12-13T11:24:48.113802+00:00 | 4.406 | 90 | 1 |
| [check-2](#check-2) | 2026-12-13T11:25:05.760752+00:00 | 4.468 | 90 | 1 |
| [check-3](#check-3) | 2026-12-13T11:25:23.314006+00:00 | 7.61 | 90 | 0 |
| [admin-login](#admin-login) | 2026-12-13T11:25:55.135783+00:00 | 2.218 | 150 | 0 |
| [pr-deploy-unit](#pr-deploy-unit) | 2026-12-13T15:29:16.217526+00:00 | 13.438 | 100 | 0 |

## core-compose-config

```text
docker compose -f deploy/compose.core.yml config --quiet
```

stdout 为空。

stderr 为空。

## preflight-version

```text
pwsh -NoProfile -File deploy/environment.ps1 preflight -PythonExecutable <python>
```

stdout

```text
OS: 10.0.26100.0; PowerShell: 7.7.0
3.12.16
Docker Compose version v5.8.1
desktop-linux
Docker Engine: 29.10.1 linux
```

stderr 为空。

## image

```text
pwsh -NoProfile -File deploy/environment.ps1 image
```

stdout 节选

```text
#14 naming to docker.io/se-testing-lab/builder:jdk25-node22 done
#14 unpacking to docker.io/se-testing-lab/builder:jdk25-node22 1.2s done
```

stderr 未摘录。

## sync

```text
pwsh -NoProfile -File deploy/environment.ps1 sync
```

stdout

```text
deploy_backend-source
```

stderr

```text
 Container deploy-builder-run-03f486a05dfc Creating
 Container deploy-builder-run-03f486a05dfc Created
```

## infra-runtime-ports

```text
docker ps --filter label=com.docker.compose.project=sconnect --format '{{.Names}}|{{.Status}}|{{.Ports}}'
```

stdout

```text
sconnect-postgres-1|Up About a minute (healthy)|127.0.0.1:28250->5432/tcp
sconnect-redis-1|Up About a minute (healthy)|127.0.0.1:28251->6379/tcp
sconnect-zookeeper-1|Up About a minute (healthy)|127.0.0.1:28252->2181/tcp
sconnect-cassandra-1|Up About a minute (healthy)|127.0.0.1:28253->9042/tcp
sconnect-kafka-3-1|Up About a minute|127.0.0.1:28256->9094/tcp
sconnect-kafka-1-1|Up About a minute|127.0.0.1:28254->9092/tcp
sconnect-kafka-2-1|Up About a minute|127.0.0.1:28255->9093/tcp
sconnect-mailpit-1|Up About a minute (healthy)|127.0.0.1:28257->1025/tcp, 127.0.0.1:28258->8025/tcp
```

stderr 为空。

## infra-repeat

```text
pwsh -NoProfile -File deploy/environment.ps1 infra
```

stdout

```text
[xinfra] compose project: sconnect
[xinfra] network:         sconnect_net
[xinfra] image ok:        postgres:16-alpine
[xinfra] image ok:        redis:7-alpine
[xinfra] image ok:        zookeeper:3.9
[xinfra] image ok:        cassandra:4.1
[xinfra] image ok:        apache/kafka:3.9.0
[xinfra] image ok:        axllent/mailpit:v1.20
[xinfra] state:           running
[xinfra] starting infrastructure
```

stderr

```text
 Container sconnect-kafka-1-1 Running
 Container sconnect-kafka-2-1 Running
 Container sconnect-cassandra-1 Running
 Container sconnect-kafka-3-1 Running
 Container sconnect-mailpit-1 Running
 Container sconnect-zookeeper-1 Running
 Container sconnect-postgres-1 Running
 Container sconnect-redis-1 Running
 Container sconnect-cassandra-1 Waiting
 Container sconnect-cassandra-1 Healthy
 Container sconnect-cassandra-init-1 Starting
 Container sconnect-cassandra-init-1 Started
 Container sconnect-kafka-3-1 Waiting
 Container sconnect-cassandra-init-1 Waiting
 Container sconnect-mailpit-1 Waiting
 Container sconnect-zookeeper-1 Waiting
 Container sconnect-postgres-1 Waiting
 Container sconnect-redis-1 Waiting
 Container sconnect-kafka-1-1 Waiting
 Container sconnect-kafka-2-1 Waiting
 Container sconnect-cassandra-1 Waiting
 Container sconnect-kafka-1-1 Healthy
 Container sconnect-postgres-1 Healthy
container sconnect-cassandra-init-1 exited (0)
Stop-WithError: <repo>\app\script\xinfra.ps1:58
Line |
  58 |  … DE -ne 0) { Stop-WithError "infrastructure startup failed (Docker exi …
     |                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
     | [xinfra] infrastructure startup failed (Docker exit 1)
Exception: <repo>\deploy\environment.ps1:66
Line |
  66 |     if ($LASTEXITCODE -ne 0) { throw 'Infrastructure startup failed' }
     |                                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
     | Infrastructure startup failed
```

## infra-repeat-fixed

```text
pwsh -NoProfile -File deploy/environment.ps1 infra
```

stdout

```text
[xinfra] compose project: sconnect
[xinfra] network:         sconnect_net
[xinfra] image ok:        postgres:16-alpine
[xinfra] image ok:        redis:7-alpine
[xinfra] image ok:        zookeeper:3.9
[xinfra] image ok:        cassandra:4.1
[xinfra] image ok:        apache/kafka:3.9.0
[xinfra] image ok:        axllent/mailpit:v1.20
[xinfra] state:           running
[xinfra] starting infrastructure
NAME                   IMAGE                   COMMAND                  SERVICE     CREATED          STATUS                    PORTS
sconnect-cassandra-1   cassandra:4.1           "docker-entrypoint.s…"   cassandra   10 minutes ago   Up 10 minutes (healthy)   127.0.0.1:28253->9042/tcp
sconnect-kafka-1-1     apache/kafka:3.9.0      "/__cacert_entrypoin…"   kafka-1     10 minutes ago   Up 10 minutes             127.0.0.1:28254->9092/tcp
sconnect-kafka-2-1     apache/kafka:3.9.0      "/__cacert_entrypoin…"   kafka-2     10 minutes ago   Up 10 minutes             127.0.0.1:28255->9093/tcp
sconnect-kafka-3-1     apache/kafka:3.9.0      "/__cacert_entrypoin…"   kafka-3     10 minutes ago   Up 10 minutes             127.0.0.1:28256->9094/tcp
sconnect-mailpit-1     axllent/mailpit:v1.20   "/mailpit"               mailpit     10 minutes ago   Up 10 minutes (healthy)   127.0.0.1:28257->1025/tcp, 127.0.0.1:28258->8025/tcp
sconnect-postgres-1    postgres:16-alpine      "docker-entrypoint.s…"   postgres    10 minutes ago   Up 10 minutes (healthy)   127.0.0.1:28250->5432/tcp
sconnect-redis-1       redis:7-alpine          "docker-entrypoint.s…"   redis       10 minutes ago   Up 10 minutes (healthy)   127.0.0.1:28251->6379/tcp
sconnect-zookeeper-1   zookeeper:3.9           "/docker-entrypoint.…"   zookeeper   10 minutes ago   Up 10 minutes (healthy)   127.0.0.1:28252->2181/tcp
```

stderr

```text
 Container sconnect-kafka-1-1 Running
 Container sconnect-mailpit-1 Running
 Container sconnect-zookeeper-1 Running
 Container sconnect-redis-1 Running
 Container sconnect-cassandra-1 Running
 Container sconnect-kafka-3-1 Running
 Container sconnect-postgres-1 Running
 Container sconnect-kafka-2-1 Running
 Container sconnect-cassandra-1 Waiting
 Container sconnect-kafka-3-1 Waiting
 Container sconnect-postgres-1 Waiting
 Container sconnect-kafka-2-1 Waiting
 Container sconnect-kafka-1-1 Waiting
 Container sconnect-mailpit-1 Waiting
 Container sconnect-zookeeper-1 Waiting
 Container sconnect-redis-1 Waiting
 Container sconnect-kafka-3-1 Healthy
 Container sconnect-redis-1 Healthy
 Container sconnect-cassandra-1 Healthy
 Container sconnect-postgres-1 Healthy
 Container sconnect-kafka-2-1 Healthy
 Container sconnect-zookeeper-1 Healthy
 Container sconnect-kafka-1-1 Healthy
 Container sconnect-mailpit-1 Healthy
 Container sconnect-cassandra-init-run-3ceba0f2d7eb Creating
 Container sconnect-cassandra-init-run-3ceba0f2d7eb Created
```

## initialize

```text
pwsh -NoProfile -File deploy/environment.ps1 initialize
```

stdout 节选

```text
2026-12-13 11:24:19,227 [main] WARN  c.s.server.dao.util.ImageUtils - Couldn't process image/png (PNG-IHDR) with ImageIO, leaving preview as original image
```

stderr 未摘录。

## up

```text
pwsh -NoProfile -File deploy/environment.ps1 up
```

stdout 为空。

stderr

```text
 Container deploy-console-1 Running
 Container deploy-core-1 Creating
 Container deploy-core-1 Created
 Container deploy-core-1 Starting
 Container deploy-core-1 Started
```

## check-1

```text
pwsh -NoProfile -File deploy/environment.ps1 check
```

stdout

```text
NAME               IMAGE                                 COMMAND                  SERVICE   CREATED             STATUS             PORTS
deploy-console-1   se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   console   About an hour ago   Up About an hour   127.0.0.1:28100->3001/tcp
deploy-core-1      se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   core      5 seconds ago       Up 4 seconds       127.0.0.1:28280->28280/tcp
```

stderr

```text
Invoke-RestMethod: <repo>\deploy\environment.ps1:92
Line |
  92 |      $response=Invoke-RestMethod -Uri $uri -TimeoutSec 20 -NoProxy
     |                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
     | The response ended prematurely. (ResponseEnded)
```

## check-2

```text
pwsh -NoProfile -File deploy/environment.ps1 check
```

stdout

```text
NAME               IMAGE                                 COMMAND                  SERVICE   CREATED             STATUS             PORTS
deploy-console-1   se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   console   About an hour ago   Up About an hour   127.0.0.1:28100->3001/tcp
deploy-core-1      se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   core      23 seconds ago      Up 22 seconds      127.0.0.1:28280->28280/tcp
```

stderr

```text
Invoke-RestMethod: <repo>\deploy\environment.ps1:92
Line |
  92 |      $response=Invoke-RestMethod -Uri $uri -TimeoutSec 20 -NoProxy
     |                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
     | The response ended prematurely. (ResponseEnded)
```

## check-3

```text
pwsh -NoProfile -File deploy/environment.ps1 check
```

stdout

```text
NAME               IMAGE                                 COMMAND                  SERVICE   CREATED             STATUS             PORTS
deploy-console-1   se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   console   About an hour ago   Up About an hour   127.0.0.1:28100->3001/tcp
deploy-core-1      se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   core      41 seconds ago      Up 40 seconds      127.0.0.1:28280->28280/tcp
http://127.0.0.1:28280/api/noauth/setup/state => ACCOUNT_REQUIRED
http://127.0.0.1:28100/api/noauth/setup/state => ACCOUNT_REQUIRED
```

stderr 为空。

## admin-login

```text
<python> -B .tmp/setup-smoke.py
```

该命令调用当次运行的本地验证脚本。账户信息由本机读取，下面保留状态与断言结果。

stdout

```text
Initial setup state through core and console: ACCOUNT_REQUIRED
Local administrator initialized with the generated local account
Core and console both report READY
Administrator login and current-user API passed through console
```

stderr 为空。

## pr-deploy-unit

```text
<python> -B -m unittest discover -s deploy/tests -v
```

stdout 为空。

stderr

```text
test_failed_initializer_fails_startup (test_infra_startup.InfraStartupTests.test_failed_initializer_fails_startup) ... ok
test_failed_readiness_stops_before_initializer (test_infra_startup.InfraStartupTests.test_failed_readiness_stops_before_initializer) ... ok
test_startup_waits_for_services_then_runs_one_shot_initializer (test_infra_startup.InfraStartupTests.test_startup_waits_for_services_then_runs_one_shot_initializer) ... ok
test_authenticated_proxy_is_rejected (test_prepare.PrepareTests.test_authenticated_proxy_is_rejected) ... ok
test_database_injection_is_rejected (test_prepare.PrepareTests.test_database_injection_is_rejected) ... ok
test_fresh_local_configuration_uses_lf_and_random_secret (test_prepare.PrepareTests.test_fresh_local_configuration_uses_lf_and_random_secret) ... ok
test_repeat_preserves_credentials_and_core_environment (test_prepare.PrepareTests.test_repeat_preserves_credentials_and_core_environment) ... ok

----------------------------------------------------------------------
Ran 7 tests in 12.236s

OK
```
