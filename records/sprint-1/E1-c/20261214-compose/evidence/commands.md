# E1-c 命令及运行输出

在仓库根目录执行，基础提交为 `6571b22`，含待提交的部署改动。每条命令以参数数组展示。`<repo>` 和 `<python>` 表示本机路径。终端颜色、行尾空白和换行已规范化。镜像下载、依赖与构建输出取关键行，其余条目保留两路文本。

`up` 和 `compose-repeat` 使用 `SC_SIMULATION_CONTEXT=../.tmp/member5-handoff/s1b` 和 `SC_SIMULATION_IMAGE=se-testing-lab/simulation:verified-e76c589`。临时依赖缓存和独立分支准备命令用于本轮验证。通用复验入口见[部署指南](../../../../../deploy/README.md)。

## image

UTC 2026-12-14T12:20:30.556400+00:00 · 960.843 秒 · timeout · 退出码 未取得

```json
["docker", "build", "--progress=plain", "-t", "se-testing-lab/simulation:sprint1", ".tmp/member5-handoff/s1b"]
```

stdout 为空。

stderr 节选

```text
#8 152.3   Downloading scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl.metadata (62 kB)
#8 562.7 Downloading scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (35.3 MB)
```

## network-red

UTC 2026-12-14T12:21:30.925110+00:00 · 3.703 秒 · failed · 退出码 1

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-p", "test_simulation.py", "-v"]
```

stdout 为空。

stderr

```text
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... FAIL

======================================================================
FAIL: test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<repo>/deploy\tests\test_simulation.py", line 22, in test_simulation_shares_core_network_without_publishing_ports
    self.assertIn("simulation", list(services))
AssertionError: 'simulation' not found in ['console', 'core']

----------------------------------------------------------------------
Ran 1 test in 2.848s

FAILED (failures=1)
```

## network-green

UTC 2026-12-14T12:22:40.637885+00:00 · 3.953 秒 · passed · 退出码 0

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-p", "test_simulation.py", "-v"]
```

stdout 为空。

stderr

```text
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok

----------------------------------------------------------------------
Ran 1 test in 3.074s

OK
```

## wheels-complete

UTC 2026-12-14T12:29:10.849714+00:00 · 4.219 秒 · passed · 退出码 0

```json
["<python>", "-B", ".tmp/member5-handoff/wheel-cache.py"]
```

stdout 节选

```text
Verified 31 pinned wheels.
```

stderr 为空。

## image-local

UTC 2026-12-14T12:29:16.058223+00:00 · 58.625 秒 · passed · 退出码 0

```json
["docker", "build", "--progress=plain", "-t", "se-testing-lab/simulation:verified-e76c589", ".tmp/member5-handoff/s1b-offline"]
```

stdout 为空。

stderr 节选

```text
#9 17.89 No broken requirements found.
#11 exporting manifest list sha256:8f7689cdc2dd80a9a98aca2d885459259c8b35554ea6111d85f9056e3e4a1790 0.0s done
#11 naming to docker.io/se-testing-lab/simulation:verified-e76c589 done
#11 unpacking to docker.io/se-testing-lab/simulation:verified-e76c589
#11 unpacking to docker.io/se-testing-lab/simulation:verified-e76c589 5.4s done
```

## deploy-final

UTC 2026-12-14T12:30:33.773552+00:00 · 9.157 秒 · passed · 退出码 0

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-v"]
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
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok
test_accepts_reference_values_by_id (test_simulation.SimulationResultTests.test_accepts_reference_values_by_id) ... ok
test_rejects_duplicate_bus_and_out_of_tolerance_values (test_simulation.SimulationResultTests.test_rejects_duplicate_bus_and_out_of_tolerance_values) ... ok
test_rejects_incorrect_loading_units (test_simulation.SimulationResultTests.test_rejects_incorrect_loading_units) ... ok
test_rejects_wrong_case_and_unconverged_result (test_simulation.SimulationResultTests.test_rejects_wrong_case_and_unconverged_result) ... ok

----------------------------------------------------------------------
Ran 12 tests in 8.240s

OK
```

## up

UTC 2026-12-14T12:31:07.196409+00:00 · 8.641 秒 · passed · 退出码 0

```json
["docker", "compose", "-f", "deploy/compose.core.yml", "-f", "deploy/compose.simulation.yml", "up", "-d", "--no-build", "--no-deps", "--wait", "--wait-timeout", "100", "simulation"]
```

stdout 为空。

stderr

```text
Container deploy-simulation-1 Creating
 Container deploy-simulation-1 Created
 Container deploy-simulation-1 Starting
 Container deploy-simulation-1 Started
 Container deploy-simulation-1 Waiting
 Container deploy-simulation-1 Healthy
```

## core-probe

UTC 2026-12-14T12:31:16.921424+00:00 · 19.343 秒 · passed · 退出码 0

```json
["<python>", "-B", "deploy/check_simulation.py"]
```

stdout

```text
simulation: healthy, network=sconnect_net, published ports=0
/health  HTTP 200
/simulate two-bus-20kv-v1 HTTP 200
buses [{"id": "BUS-SLACK", "voltagePu": 1.0}, {"id": "BUS-LOAD", "voltagePu": 0.9991989968543008}]
lines [{"id": "LINE-1", "loadingPercent": 30.16272930776498}]
/simulate missing HTTP 404
PASS core container to simulation (HTTP, fixed case, UNKNOWN_CASE)
deploy-simulation-1 CPU=19.26% memory=126MiB / 7.618GiB
```

stderr 为空。

## client

UTC 2026-12-14T12:31:36.634604+00:00 · 4.64 秒 · passed · 退出码 0

```json
["docker", "run", "--rm", "--network", "sconnect_net", "--pull", "never", "--mount", "type=bind,src=<repo>/.tmp\\member5-handoff\\b1b\\SimulationClient.java,dst=/src/SimulationClient.java,readonly", "--mount", "type=bind,src=<repo>/records\\sprint-1\\E1-c\\20261214-compose\\ClientSmoke.java,dst=/src/ClientSmoke.java,readonly", "--workdir", "/tmp", "se-testing-lab/builder:jdk25-node22", "sh", "-c", "javac -d /tmp /src/SimulationClient.java /src/ClientSmoke.java && java -cp /tmp ClientSmoke"]
```

stdout

```text
{"buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9991989968543008}],"caseId":"two-bus-20kv-v1","converged":true,"lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}

PASS unknown case rejected by the HTTP client
```

stderr 为空。

## compose-repeat

UTC 2026-12-14T12:34:41.016685+00:00 · 3.203 秒 · passed · 退出码 0

```json
["docker", "compose", "-f", "deploy/compose.core.yml", "-f", "deploy/compose.simulation.yml", "up", "-d", "--no-build", "--no-deps", "--wait", "--wait-timeout", "60", "simulation"]
```

stdout 为空。

stderr

```text
Container deploy-simulation-1 Running
 Container deploy-simulation-1 Waiting
 Container deploy-simulation-1 Healthy
```

## repeat-probe

UTC 2026-12-14T12:34:45.197416+00:00 · 21.641 秒 · passed · 退出码 0

```json
["<python>", "-B", "deploy/check_simulation.py"]
```

stdout

```text
simulation: healthy, network=sconnect_net, published ports=0
/health  HTTP 200
/simulate two-bus-20kv-v1 HTTP 200
buses [{"id": "BUS-SLACK", "voltagePu": 1.0}, {"id": "BUS-LOAD", "voltagePu": 0.9991989968543008}]
lines [{"id": "LINE-1", "loadingPercent": 30.16272930776498}]
/simulate missing HTTP 404
PASS core container to simulation (HTTP, fixed case, UNKNOWN_CASE)
deploy-simulation-1 CPU=0.01% memory=129.2MiB / 7.618GiB
```

stderr 为空。

## isolated

UTC 2026-12-14T12:35:59.483564+00:00 · 6.234 秒 · passed · 退出码 0

```json
["<python>", "-B", ".tmp/member5-handoff/prepare-e1c.py"]
```

stdout

```text
PASS Java client body checked against reference + unknown case correctly rejected
```

stderr

```text
test_authenticated_proxy_is_rejected (test_prepare.PrepareTests.test_authenticated_proxy_is_rejected) ... ok
test_database_injection_is_rejected (test_prepare.PrepareTests.test_database_injection_is_rejected) ... ok
test_fresh_local_configuration_uses_lf_and_random_secret (test_prepare.PrepareTests.test_fresh_local_configuration_uses_lf_and_random_secret) ... ok
test_repeat_preserves_credentials_and_core_environment (test_prepare.PrepareTests.test_repeat_preserves_credentials_and_core_environment) ... ok
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok
test_accepts_reference_values_by_id (test_simulation.SimulationResultTests.test_accepts_reference_values_by_id) ... ok
test_rejects_duplicate_bus_and_out_of_tolerance_values (test_simulation.SimulationResultTests.test_rejects_duplicate_bus_and_out_of_tolerance_values) ... ok
test_rejects_incorrect_loading_units (test_simulation.SimulationResultTests.test_rejects_incorrect_loading_units) ... ok
test_rejects_wrong_case_and_unconverged_result (test_simulation.SimulationResultTests.test_rejects_wrong_case_and_unconverged_result) ... ok

----------------------------------------------------------------------
Ran 9 tests in 4.307s

OK
```

## runtime

UTC 2026-12-14T12:37:34.828463+00:00 · 0.75 秒 · passed · 退出码 0

```json
["docker", "inspect", "--format", "{{.Name}} running={{.State.Running}} oom={{.State.OOMKilled}} exit={{.State.ExitCode}}", "deploy-simulation-1", "deploy-core-1", "deploy-console-1", "sconnect-kafka-1-1", "sconnect-kafka-2-1", "sconnect-kafka-3-1"]
```

stdout

```text
/deploy-simulation-1 running=true oom=false exit=0
/deploy-core-1 running=true oom=false exit=0
/deploy-console-1 running=true oom=false exit=0
/sconnect-kafka-1-1 running=false oom=true exit=137
/sconnect-kafka-2-1 running=false oom=true exit=137
/sconnect-kafka-3-1 running=false oom=true exit=137
```

stderr 为空。
