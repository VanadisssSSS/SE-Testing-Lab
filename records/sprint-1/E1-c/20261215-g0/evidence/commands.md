# E1-c 命令与结果

采集基线为 `6571b22` 加工作区部署及测试改动。按采集开始的 UTC 时间排序。参数以 JSON 数组表示，`<repo>`、`<python>` 代表本地路径。工作目录为仓库根。路径、换行和行尾空白经过规范化，空输出流省略。构建使用 `SC_SIMULATION_IMAGE=se-testing-lab/simulation:g0-185b0fc`，未设置上下文覆盖。

## before-start

UTC 2026-12-15T14:14:37.248651+00:00 · 85.329 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n(Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToUniversalTime().ToString('o')\ndocker inspect -f '{{.Name}} status={{.State.Status}} started={{.State.StartedAt}} ended={{.State.FinishedAt}} oom={{.State.OOMKilled}} code={{.State.ExitCode}} restarts={{.RestartCount}}' sconnect-kafka-1-1 sconnect-kafka-2-1 sconnect-kafka-3-1 deploy-core-1\nforeach ($i in 1..3) {\n $broker=\"sconnect-kafka-$i-1\"\n $last=docker logs --timestamps --tail 1 $broker 2>&1 | Select-Object -Last 1\n \"$broker last observed log timestamp: \"+[regex]::Match([string]$last,'^\\d{4}-[^ ]+Z').Value\n docker inspect -f '{{range .Config.Env}}{{println .}}{{end}}' $broker | Select-String '^(KAFKA_HEAP_OPTS|KAFKA_LOG_DIRS)='\n}\ndocker info --format '{{.ServerVersion}} memory={{.MemTotal}} CPUs={{.NCPU}}'\ndocker ps -a --format '{{.Names}} {{.Status}}'"]
```

stdout

```text
2026-12-15T02:04:01.4485710Z
/sconnect-kafka-1-1 status=exited started=2026-12-14T12:55:51.261843048Z ended=2026-12-15T14:11:57.766265583Z oom=false code=255 restarts=0
/sconnect-kafka-2-1 status=exited started=2026-12-14T12:55:51.475183231Z ended=2026-12-15T14:11:57.764309797Z oom=false code=255 restarts=0
/sconnect-kafka-3-1 status=exited started=2026-12-14T12:55:50.991142974Z ended=2026-12-15T14:11:57.766039298Z oom=false code=255 restarts=0
/deploy-core-1 status=exited started=2026-12-13T11:24:46.951750202Z ended=2026-12-15T14:11:57.767268274Z oom=false code=255 restarts=0
sconnect-kafka-1-1 last observed log timestamp: 2026-12-14T14:55:54.905069686Z

KAFKA_HEAP_OPTS=-Xms128m -Xmx384m -XX:ActiveProcessorCount=2
KAFKA_LOG_DIRS=/var/lib/kafka/data
sconnect-kafka-2-1 last observed log timestamp: 2026-12-14T14:55:54.904673454Z
KAFKA_HEAP_OPTS=-Xms128m -Xmx384m -XX:ActiveProcessorCount=2
KAFKA_LOG_DIRS=/var/lib/kafka/data
sconnect-kafka-3-1 last observed log timestamp: 2026-12-14T14:55:55.027338982Z
KAFKA_HEAP_OPTS=-Xms128m -Xmx384m -XX:ActiveProcessorCount=2
KAFKA_LOG_DIRS=/var/lib/kafka/data
29.10.1 memory=8179589120 CPUs=20
sconnect-kafka-2-1 Exited (255) 4 minutes ago
sconnect-kafka-3-1 Exited (255) 4 minutes ago
sconnect-kafka-1-1 Exited (255) 4 minutes ago
deploy-simulation-1 Exited (255) 4 minutes ago
deploy-core-1 Exited (255) 4 minutes ago
sconnect-cassandra-init-1 Exited (0) 2 days ago
sconnect-postgres-1 Exited (255) 4 minutes ago
sconnect-redis-1 Exited (255) 4 minutes ago
sconnect-zookeeper-1 Exited (255) 4 minutes ago
sconnect-cassandra-1 Exited (255) 4 minutes ago
sconnect-mailpit-1 Exited (255) 4 minutes ago
deploy-console-1 Exited (255) 4 minutes ago
```

## restart-infra

UTC 2026-12-15T14:16:55.320186+00:00 · 17.016 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\ndocker start sconnect-postgres-1 sconnect-redis-1 sconnect-zookeeper-1 sconnect-cassandra-1 sconnect-mailpit-1\nif ($LASTEXITCODE) { throw 'Infrastructure start failed' }\ndocker start sconnect-kafka-1-1 sconnect-kafka-2-1 sconnect-kafka-3-1 deploy-simulation-1\nif ($LASTEXITCODE) { throw 'Broker or solver start failed' }\ndocker run --rm --network none --pull never -v deploy_backend-sourc<repo>/builder:jdk25-node22 -c 'cd /src/deliverable/core/src/application/target && jar tf *-boot.jar | grep -E \"BOOT-INF/lib/jackson-(annotations|core|databind)-\"'\ndocker ps --format '{{.Names}} {{.Status}}'\nGet-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory,FreeVirtualMemory | Format-List"]
```

stdout

```text
sconnect-postgres-1
sconnect-redis-1
sconnect-zookeeper-1
sconnect-cassandra-1
sconnect-mailpit-1
sconnect-kafka-1-1
sconnect-kafka-2-1
sconnect-kafka-3-1
deploy-simulation-1
BOOT-INF/lib/jackson-databind-2.21.7.jar
BOOT-INF/lib/jackson-core-2.21.7.jar
BOOT-INF/lib/jackson-annotations-2.21.jar
sconnect-kafka-2-1 Up 12 seconds
sconnect-kafka-3-1 Up 11 seconds
sconnect-kafka-1-1 Up 12 seconds
deploy-simulation-1 Up 11 seconds (healthy)
sconnect-postgres-1 Up 14 seconds (healthy)
sconnect-redis-1 Up 13 seconds (healthy)
sconnect-zookeeper-1 Up 13 seconds (healthy)
sconnect-cassandra-1 Up 13 seconds (health: starting)
sconnect-mailpit-1 Up 13 seconds (health: starting)

FreePhysicalMemory : 1029164
FreeVirtualMemory  : 9509980
```

## start-app

UTC 2026-12-15T14:17:44.252292+00:00 · 8.235 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\nforeach ($service in 'postgres','redis','zookeeper','cassandra','mailpit') {\n $health=docker inspect -f '{{.State.Health.Status}}' \"sconnect-$service-1\"\n \"$service=$health\"\n if ($health -ne 'healthy') {throw 'Check infrastructure health first'}\n}\ndocker start deploy-core-1 deploy-console-1\nif ($LASTEXITCODE) {throw 'Core startup failed'}\ndocker stats --no-stream --format '{{.Name}} {{.MemUsage}}'"]
```

stdout

```text
postgres=healthy
redis=healthy
zookeeper=healthy
cassandra=healthy
mailpit=healthy
deploy-core-1
deploy-console-1
sconnect-kafka-2-1 533.9MiB / 1GiB
sconnect-kafka-3-1 586.4MiB / 1GiB
sconnect-kafka-1-1 441.3MiB / 1GiB
deploy-simulation-1 148.9MiB / 7.618GiB
deploy-core-1 448.3MiB / 7.618GiB
sconnect-postgres-1 32.54MiB / 1GiB
sconnect-redis-1 7.836MiB / 192MiB
sconnect-zookeeper-1 91.41MiB / 384MiB
sconnect-cassandra-1 1.462GiB / 1.75GiB
sconnect-mailpit-1 16.11MiB / 192MiB
deploy-console-1 227.8MiB / 7.618GiB
```

## client-before

UTC 2026-12-15T14:17:53.137285+00:00 · 6.719 秒 · failed · 退出码 1

```json
["docker", "run", "--rm", "--network", "sconnect_net", "--pull", "never", "--memory", "400m", "-v", "deploy_backend-source:/src:ro", "--mount", "type=bind,src=<repo>/.tmp\\member5-handoff\\dec15\\SimulationClient.java,dst=/in/SimulationClient.java,readonly", "--mount", "type=bind,src=<repo>/records\\sprint-1\\E1-c\\20261214-compose\\ClientSmoke.java,dst=/in/ClientSmoke.java,readonly", "--entrypoint", "bash", "se-testing-lab/builder:jdk25-node22", "-c", "set -eu\ncd /tmp\njar xf /src/deliverable/core/src/application/target/*-boot.jar BOOT-INF/lib\njavac -J-Xmx128m -J-XX:ActiveProcessorCount=2 -cp \"BOOT-INF/lib/*\" -d . /in/SimulationClient.java /in/ClientSmoke.java\njava -Xmx96m -XX:ActiveProcessorCount=2 -cp \".:BOOT-INF/lib/*\" ClientSmoke"]
```

stderr

```text
/in/ClientSmoke.java:12: error: incompatible types: Response cannot be converted to String
        String result = client.run("{\"caseId\":\"two-bus-20kv-v1\"}");
                                  ^
1 error
```

## schema-red

UTC 2026-12-15T14:18:21.399355+00:00 · 4.797 秒 · failed · 退出码 1

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-p", "test_simulation.py", "-v"]
```

stderr

```text
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok
test_accepts_reference_values_by_id (test_simulation.SimulationResultTests.test_accepts_reference_values_by_id) ... ok
test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) ...
  test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) (field='runId') ... FAIL
  test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) (field='extra') ... FAIL
test_g0_requires_only_id_and_measurement_in_each_row (test_simulation.SimulationResultTests.test_g0_requires_only_id_and_measurement_in_each_row) ... FAIL
test_rejects_duplicate_bus_and_out_of_tolerance_values (test_simulation.SimulationResultTests.test_rejects_duplicate_bus_and_out_of_tolerance_values) ... ok
test_rejects_incorrect_loading_units (test_simulation.SimulationResultTests.test_rejects_incorrect_loading_units) ... ok
test_rejects_wrong_case_and_unconverged_result (test_simulation.SimulationResultTests.test_rejects_wrong_case_and_unconverged_result) ... ok

======================================================================
FAIL: test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) (field='runId')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<repo>/deploy\tests\test_simulation.py", line 49, in test_g0_rejects_extra_response_fields
    with self.subTest(field=field), self.assertRaises(ValueError):
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ValueError not raised

======================================================================
FAIL: test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) (field='extra')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<repo>/deploy\tests\test_simulation.py", line 49, in test_g0_rejects_extra_response_fields
    with self.subTest(field=field), self.assertRaises(ValueError):
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ValueError not raised

======================================================================
FAIL: test_g0_requires_only_id_and_measurement_in_each_row (test_simulation.SimulationResultTests.test_g0_requires_only_id_and_measurement_in_each_row)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<repo>/deploy\tests\test_simulation.py", line 54, in test_g0_requires_only_id_and_measurement_in_each_row
    with self.assertRaises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ValueError not raised

----------------------------------------------------------------------
Ran 7 tests in 4.113s

FAILED (failures=3)
```

## client-g0

UTC 2026-12-15T14:19:02.250845+00:00 · 9.875 秒 · passed · 退出码 0

```json
["docker", "run", "--rm", "--network", "sconnect_net", "--pull", "never", "--memory", "400m", "-v", "deploy_backend-source:/src:ro", "--mount", "type=bind,src=<repo>/.tmp\\member5-handoff\\dec15\\SimulationClient.java,dst=/in/SimulationClient.java,readonly", "--mount", "type=bind,src=<repo>/deploy\\tests\\ClientSmoke.java,dst=/in/ClientSmoke.java,readonly", "--entrypoint", "bash", "se-testing-lab/builder:jdk25-node22", "-c", "set -eu\ncd /tmp\njar xf /src/deliverable/core/src/application/target/*-boot.jar BOOT-INF/lib\njavac -J-Xmx128m -J-XX:ActiveProcessorCount=2 -cp \"BOOT-INF/lib/*\" -d . /in/SimulationClient.java /in/ClientSmoke.java\njava -Xmx96m -XX:ActiveProcessorCount=2 -cp \".:BOOT-INF/lib/*\" ClientSmoke"]
```

stdout

```text
PASS synthetic 500 INTERNAL_ERROR, 500 UNKNOWN_CASE, 404 INTERNAL_ERROR rejected
HTTP 200 {"buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9991989968543008}],"caseId":"two-bus-20kv-v1","converged":true,"lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}
PASS real HTTP 200 fields and numeric references, HTTP 404 UNKNOWN_CASE
```

## simulation-g0

UTC 2026-12-15T14:19:19.461471+00:00 · 12.203 秒 · passed · 退出码 0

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
deploy-simulation-1 CPU=0.01% memory=191.4MiB / 7.618GiB
```

## app-ready

UTC 2026-12-15T14:19:31.136813+00:00 · 5.703 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/environment.ps1", "check"]
```

stdout

```text
NAME                  IMAGE                                        COMMAND                  SERVICE      CREATED        STATUS                   PORTS
deploy-console-1      se-testing-lab/builder:jdk25-node22          "/usr/local/bin/mvn-…"   console      2 days ago     Up About a minute        127.0.0.1:28100->3001/tcp
deploy-core-1         se-testing-lab/builder:jdk25-node22          "/usr/local/bin/mvn-…"   core         2 days ago     Up About a minute        127.0.0.1:28280->28280/tcp
deploy-simulation-1   se-testing-lab/simulation:verified-e76c589   "waitress-serve --li…"   simulation   26 hours ago   Up 2 minutes (healthy)   8080/tcp
http://127.0.0.1:28280/api/noauth/setup/state => READY
http://127.0.0.1:28100/api/noauth/setup/state => READY
```

## resources

UTC 2026-12-15T14:20:13.022707+00:00 · 7.656 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n$nodes=@('deploy-console-1','deploy-core-1','deploy-simulation-1','sconnect-postgres-1','sconnect-cassandra-1','sconnect-mailpit-1','sconnect-redis-1','sconnect-zookeeper-1','sconnect-kafka-1-1','sconnect-kafka-2-1','sconnect-kafka-3-1')\n$details=docker inspect @nodes | ConvertFrom-Json\nif ($LASTEXITCODE -ne 0 -or $details.Count -ne 11) { throw 'Missing container' }\nforeach ($item in $details) {\n $health=$item.State.Health.Status\n $ports=@($item.NetworkSettings.Ports.PSObject.Properties | ForEach-Object {$_.Value} | Where-Object { $_.HostPort })\n $addresses=@($ports | ForEach-Object {\"$($_.HostIp):$($_.HostPort)\"})\n \"$($item.Name) running=$($item.State.Running) health=$health oom=$($item.State.OOMKilled) restarts=$($item.RestartCount) published=$($addresses -join ',')\"\n if (-not $item.State.Running -or $item.State.OOMKilled -or ($health -and $health -ne 'healthy')) {throw 'Unhealthy container'}\n if (($ports | Where-Object {$_.HostIp -notin '127.0.0.1','::1'}) -or ($item.Name -eq '/deploy-simulation-1' -and $ports.Count)) { throw 'Unexpected port binding' }\n if ($item.Name -match '^/sconnect-kafka-') {\n  docker exec ($item.Name.TrimStart('/')) sh -c 'grep -Fx \"oom_kill 0\" /sys/fs/cgroup/memory.events && grep -Fx \"log.dirs=/var/lib/kafka/data\" /opt/kafka/config/server.properties'\n  if ($LASTEXITCODE) {throw 'Kafka verification failed'}\n }\n}\ndocker stats --no-stream --format '{{.Name}} CPU={{.CPUPerc}} memory={{.MemUsage}}' @nodes\ndocker exec deploy-core-1 sh -c 'head -3 /proc/meminfo; cat /proc/swaps'"]
```

stdout

```text
/deploy-console-1 running=True health= oom=False restarts=0 published=127.0.0.1:28100
/deploy-core-1 running=True health= oom=False restarts=0 published=127.0.0.1:28280
/deploy-simulation-1 running=True health=healthy oom=False restarts=0 published=
/sconnect-postgres-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28250
/sconnect-cassandra-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28253
/sconnect-mailpit-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28257,127.0.0.1:28258
/sconnect-redis-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28251
/sconnect-zookeeper-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28252
/sconnect-kafka-1-1 running=True health= oom=False restarts=0 published=127.0.0.1:28254
oom_kill 0
log.dirs=/var/lib/kafka/data
/sconnect-kafka-2-1 running=True health= oom=False restarts=0 published=127.0.0.1:28255
oom_kill 0
log.dirs=/var/lib/kafka/data
/sconnect-kafka-3-1 running=True health= oom=False restarts=0 published=127.0.0.1:28256
oom_kill 0
log.dirs=/var/lib/kafka/data
deploy-console-1 CPU=0.00% memory=893MiB / 7.618GiB
deploy-core-1 CPU=25.36% memory=1.417GiB / 7.618GiB
deploy-simulation-1 CPU=0.01% memory=191.4MiB / 7.618GiB
sconnect-postgres-1 CPU=0.00% memory=67.71MiB / 1GiB
sconnect-cassandra-1 CPU=1.26% memory=1.473GiB / 1.75GiB
sconnect-mailpit-1 CPU=0.00% memory=19.07MiB / 192MiB
sconnect-redis-1 CPU=3.02% memory=18MiB / 192MiB
sconnect-zookeeper-1 CPU=0.16% memory=116.1MiB / 384MiB
sconnect-kafka-1-1 CPU=5.25% memory=452.7MiB / 1GiB
sconnect-kafka-2-1 CPU=7.23% memory=464.3MiB / 1GiB
sconnect-kafka-3-1 CPU=11.69% memory=515.2MiB / 1GiB
MemTotal:        7987880 kB
MemFree:           98660 kB
MemAvailable:    1811096 kB
Filename				Type		Size		Used		Priority
/dev/sdc                                partition	2097152		6920		-2
```

## replication

UTC 2026-12-15T14:20:42.135108+00:00 · 5.625 秒 · passed · 退出码 0

```json
["docker", "run", "--rm", "--pull", "never", "--network", "sconnect_net", "--memory", "280m", "-e", "KAFKA_HEAP_OPTS=-Xms16m -Xmx96m -XX:ActiveProcessorCount=2", "--entrypoint", "/bin/bash", "apache/kafka:3.9.0", "-c", "set -euo pipefail\ncd /opt/kafka/bin\n./kafka-metadata-quorum.sh --bootstrap-server kafka-1:29092 describe --status | grep -E 'LeaderId:|MaxFollowerLag:|CurrentVoters:'\n./kafka-topics.sh --bootstrap-server kafka-2:29092 --describe | awk '/PartitionCount:/ {topics++} /Partition: / {p++;for(i=1;i<=NF;i++) {if($i==\"Leader:\" && $(i+1) !~ /^[123]$/) missing++; if($i==\"Replicas:\") {rf=split($(i+1),r,\",\"); count[rf]++} if($i==\"Isr:\") {isr=split($(i+1),s,\",\"); if(rf!=isr) under++} }} END{for (a in count) print \"replication_factor=\"a, \"partitions=\"count[a];print \"topics=\"topics+0,\"partitions=\"p+0,\"under_replicated=\"under+0,\"missing_leaders=\"missing+0; if(!p || under || missing) exit 1}'\n./kafka-consumer-groups.sh --bootstrap-server kafka-3:29092 --list --state | awk 'NR>1 {if ($2==\"Stable\") stable++; n++} END {print \"consumer_groups=\"n+0,\"stable=\"stable+0}'"]
```

stdout

```text
LeaderId:               3
MaxFollowerLag:         0
CurrentVoters:          [{"id": 1, "directoryId": null, "endpoints": ["CONTROLLER://kafka-1:29093"]}, {"id": 2, "directoryId": null, "endpoints": ["CONTROLLER://kafka-2:29093"]}, {"id": 3, "directoryId": null, "endpoints": ["CONTROLLER://kafka-3:29093"]}]
replication_factor=1 partitions=263
replication_factor=3 partitions=50
topics=219 partitions=313 under_replicated=0 missing_leaders=0
consumer_groups=88 stable=88
```

## independent

UTC 2026-12-15T14:21:43.222425+00:00 · 0.625 秒 · passed · 退出码 0

```json
["<python>", "-B", ".tmp/member5-handoff/dec15/check_reference.py", ".tmp/member5-handoff/dec15/live-result.json"]
```

stdout

```text
{
  "reference": {
    "voltagePu": 0.9991989968543008,
    "loadingPercent": 30.162729307766934,
    "angleDegrees": -0.048740459721549646
  },
  "absoluteDifferences": {
    "BUS-SLACK": 0.0,
    "BUS-LOAD": 0.0,
    "LINE-1": 1.9539925233402755e-12
  },
  "scope": "exported-result verification; not live integration",
  "tolerances": "candidate from PR #11; leader approval pending"
}
```

## guard-red

UTC 2026-12-15T14:22:18.178912+00:00 · 8.282 秒 · failed · 退出码 1

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-p", "test_infra_startup.py", "-v"]
```

stderr

```text
test_all_brokers_leave_native_memory_and_use_their_own_volume (test_infra_startup.InfraStartupTests.test_all_brokers_leave_native_memory_and_use_their_own_volume) ... ok
test_failed_initializer_fails_startup (test_infra_startup.InfraStartupTests.test_failed_initializer_fails_startup) ... ok
test_failed_readiness_stops_before_initializer (test_infra_startup.InfraStartupTests.test_failed_readiness_stops_before_initializer) ... ok
test_failure_to_inspect_logs_stops_startup (test_infra_startup.InfraStartupTests.test_failure_to_inspect_logs_stops_startup) ... FAIL
test_legacy_kafka_logs_stop_before_recreation (test_infra_startup.InfraStartupTests.test_legacy_kafka_logs_stop_before_recreation) ... FAIL
test_startup_waits_for_services_then_runs_one_shot_initializer (test_infra_startup.InfraStartupTests.test_startup_waits_for_services_then_runs_one_shot_initializer) ... ok

======================================================================
FAIL: test_failure_to_inspect_logs_stops_startup (test_infra_startup.InfraStartupTests.test_failure_to_inspect_logs_stops_startup)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<repo>/deploy\tests\test_infra_startup.py", line 69, in test_failure_to_inspect_logs_stops_startup
    self.assertNotEqual(result.returncode, 0)
AssertionError: 0 == 0

======================================================================
FAIL: test_legacy_kafka_logs_stop_before_recreation (test_infra_startup.InfraStartupTests.test_legacy_kafka_logs_stop_before_recreation)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<repo>/deploy\tests\test_infra_startup.py", line 63, in test_legacy_kafka_logs_stop_before_recreation
    self.assertNotEqual(result.returncode, 0)
AssertionError: 0 == 0

----------------------------------------------------------------------
Ran 6 tests in 7.657s

FAILED (failures=2)
```

## capture-tests

UTC 2026-12-15T14:23:12.299886+00:00 · 1.485 秒 · passed · 退出码 0

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "records/tests", "-v"]
```

stderr

```text
test_existing_run_cannot_be_overwritten (test_capture.CaptureTests.test_existing_run_cannot_be_overwritten) ... ok
test_launch_error_records_reason (test_capture.CaptureTests.test_launch_error_records_reason) ... ok
test_nonzero_exit_retains_both_streams (test_capture.CaptureTests.test_nonzero_exit_retains_both_streams) ... ok
test_timeout_preserves_partial_output (test_capture.CaptureTests.test_timeout_preserves_partial_output) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.651s

OK
```

## deploy-green

UTC 2026-12-15T14:23:15.596580+00:00 · 10.016 秒 · passed · 退出码 0

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-v"]
```

stderr

```text
test_all_brokers_leave_native_memory_and_use_their_own_volume (test_infra_startup.InfraStartupTests.test_all_brokers_leave_native_memory_and_use_their_own_volume) ... ok
test_failed_initializer_fails_startup (test_infra_startup.InfraStartupTests.test_failed_initializer_fails_startup) ... ok
test_failed_readiness_stops_before_initializer (test_infra_startup.InfraStartupTests.test_failed_readiness_stops_before_initializer) ... ok
test_failure_to_inspect_logs_stops_startup (test_infra_startup.InfraStartupTests.test_failure_to_inspect_logs_stops_startup) ... ok
test_legacy_kafka_logs_stop_before_recreation (test_infra_startup.InfraStartupTests.test_legacy_kafka_logs_stop_before_recreation) ... ok
test_startup_waits_for_services_then_runs_one_shot_initializer (test_infra_startup.InfraStartupTests.test_startup_waits_for_services_then_runs_one_shot_initializer) ... ok
test_authenticated_proxy_is_rejected (test_prepare.PrepareTests.test_authenticated_proxy_is_rejected) ... ok
test_database_injection_is_rejected (test_prepare.PrepareTests.test_database_injection_is_rejected) ... ok
test_fresh_local_configuration_uses_lf_and_random_secret (test_prepare.PrepareTests.test_fresh_local_configuration_uses_lf_and_random_secret) ... ok
test_repeat_preserves_credentials_and_core_environment (test_prepare.PrepareTests.test_repeat_preserves_credentials_and_core_environment) ... ok
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok
test_accepts_reference_values_by_id (test_simulation.SimulationResultTests.test_accepts_reference_values_by_id) ... ok
test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) ... ok
test_g0_requires_only_id_and_measurement_in_each_row (test_simulation.SimulationResultTests.test_g0_requires_only_id_and_measurement_in_each_row) ... ok
test_rejects_duplicate_bus_and_out_of_tolerance_values (test_simulation.SimulationResultTests.test_rejects_duplicate_bus_and_out_of_tolerance_values) ... ok
test_rejects_incorrect_loading_units (test_simulation.SimulationResultTests.test_rejects_incorrect_loading_units) ... ok
test_rejects_wrong_case_and_unconverged_result (test_simulation.SimulationResultTests.test_rejects_wrong_case_and_unconverged_result) ... ok

----------------------------------------------------------------------
Ran 17 tests in 9.402s

OK
```

## client-repeat

UTC 2026-12-15T14:23:29.711425+00:00 · 14.718 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/check_client.ps1", "-ClientSource", ".tmp/member5-handoff/dec15/SimulationClient.java"]
```

stdout

```text
PASS synthetic 500 INTERNAL_ERROR, 500 UNKNOWN_CASE, 404 INTERNAL_ERROR rejected
HTTP 200 {"buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9991989968543008}],"caseId":"two-bus-20kv-v1","converged":true,"lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}
PASS real HTTP 200 fields and numeric references, HTTP 404 UNKNOWN_CASE
```

## syntax

UTC 2026-12-15T14:24:01.627583+00:00 · 8.5 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\nforeach ($f in 'app/script/xinfra.ps1','deploy/environment.ps1','deploy/check_client.ps1') {\n $tokens=$null\n $errors=$null\n $ast=[Management.Automation.Language.Parser]::ParseFile((Resolve-Path $f),[ref]$tokens,[ref]$errors)\n if ($errors.Count) {throw \"$f failed parsing\"}\n \"PASS PowerShell $f\"\n}\nforeach ($f in 'app/script/xinfra.sh','deploy/build-backend.sh') {\n & '<git-bash>' -n $f\n if ($LASTEXITCODE) {throw \"$f failed parsing\"}\n \"PASS Bash $f\"\n}\n$rows=docker ps -a --filter 'label=com.docker.compose.project=sconnect' --format '{{.ID}} {{.Label \"com.docker.compose.service\"}}'\n$brokers=0\nforeach ($entry in $rows) {\n if ($entry -notmatch '^([a-f0-9]+) (kafka-[123])$') {continue}\n $name=$Matches[2]\n $changes=docker diff $Matches[1]\n if ($LASTEXITCODE -ne 0 -or ($changes -match '^[AC] /tmp/kafka-logs/meta\\.properties$')) {throw 'Legacy storage guard failed'}\n $brokers++\n \"PASS $name storage\"\n}\nif ($brokers -ne 3) {throw 'Expected 3 live brokers'}\ndocker compose -f app/script/deploy/infra.yml config -q\nif ($LASTEXITCODE) {throw 'Invalid Compose file'}\ndocker compose -f deploy/compose.core.yml -f deploy/compose.simulation.yml config --no-env-resolution -q\nif ($LASTEXITCODE) {throw 'Invalid simulation override'}\n'PASS Compose'"]
```

stdout

```text
PASS PowerShell app/script/xinfra.ps1
PASS PowerShell deploy/environment.ps1
PASS PowerShell deploy/check_client.ps1
PASS Bash app/script/xinfra.sh
PASS Bash deploy/build-backend.sh
PASS kafka-2 storage
PASS kafka-3 storage
PASS kafka-1 storage
PASS Compose
```

## compose-repeat

UTC 2026-12-15T14:25:15.539847+00:00 · 11.188 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n. ./app/script/_deploy-common.ps1\nImport-Config\nSet-Profile containers\n$env:INFRA_PUBLISH_PREFIX='127.0.0.1:'\nif ($env:COMPOSE_PROJECT_NAME -ne 'sconnect' -or $env:INFRA_NETWORK -ne 'sconnect_net') {throw 'Unexpected project'}\n$ids=@(docker ps --format '{{.ID}} {{.Names}}' | Where-Object {$_ -match ' (deploy-|sconnect-)'})\nif ($ids.Count -ne 11) {throw 'Current stack is incomplete'}\nInvoke-ComposeInfra -Arguments @('up','-d','--pull','never','--no-recreate','--wait','--wait-timeout','120','postgres','redis','zookeeper','cassandra','mailpit','kafka-1','kafka-2','kafka-3')\nif ($LASTEXITCODE) {throw 'Infra failed'}\n$env:COMPOSE_PROJECT_NAME='deploy'\n$env:SC_SIMULATION_CONTEXT='../.tmp/member5-handoff/s1b'\n$env:SC_SIMULATION_IMAGE='se-testing-lab/simulation:verified-e76c589'\ndocker compose -f deploy/compose.core.yml -f deploy/compose.simulation.yml up -d --no-build --no-recreate --pull never --wait --wait-timeout 100 core console simulation\nif ($LASTEXITCODE) {throw 'Failed deployment'}\n$now=@(docker ps --format '{{.ID}} {{.Names}}' | Where-Object {$_ -match ' (deploy-|sconnect-)'})\nif (Compare-Object $ids $now) {throw 'Container IDs changed'}\n'PASS all 11 container IDs preserved'\npwsh -NoProfile -File deploy/environment.ps1 check\nif ($LASTEXITCODE) {throw 'Application check failed'}"]
```

stdout

```text
PASS all 11 container IDs preserved
NAME                  IMAGE                                        COMMAND                  SERVICE      CREATED        STATUS                   PORTS
deploy-console-1      se-testing-lab/builder:jdk25-node22          "/usr/local/bin/mvn-…"   console      2 days ago     Up 7 minutes             127.0.0.1:28100->3001/tcp
deploy-core-1         se-testing-lab/builder:jdk25-node22          "/usr/local/bin/mvn-…"   core         2 days ago     Up 7 minutes             127.0.0.1:28280->28280/tcp
deploy-simulation-1   se-testing-lab/simulation:verified-e76c589   "waitress-serve --li…"   simulation   26 hours ago   Up 8 minutes (healthy)   8080/tcp
http://127.0.0.1:28280/api/noauth/setup/state => READY
http://127.0.0.1:28100/api/noauth/setup/state => READY
```

stderr

```text
Container sconnect-cassandra-1 Running
 Container sconnect-kafka-3-1 Running
 Container sconnect-mailpit-1 Running
 Container sconnect-kafka-2-1 Running
 Container sconnect-redis-1 Running
 Container sconnect-zookeeper-1 Running
 Container sconnect-kafka-1-1 Running
 Container sconnect-postgres-1 Running
 Container sconnect-redis-1 Waiting
 Container sconnect-zookeeper-1 Waiting
 Container sconnect-kafka-1-1 Waiting
 Container sconnect-postgres-1 Waiting
 Container sconnect-cassandra-1 Waiting
 Container sconnect-kafka-3-1 Waiting
 Container sconnect-mailpit-1 Waiting
 Container sconnect-kafka-2-1 Waiting
 Container sconnect-kafka-3-1 Healthy
 Container sconnect-mailpit-1 Healthy
 Container sconnect-cassandra-1 Healthy
 Container sconnect-zookeeper-1 Healthy
 Container sconnect-postgres-1 Healthy
 Container sconnect-kafka-1-1 Healthy
 Container sconnect-kafka-2-1 Healthy
 Container sconnect-redis-1 Healthy
 Container deploy-console-1 Running
 Container deploy-simulation-1 Running
 Container deploy-core-1 Running
 Container deploy-console-1 Waiting
 Container deploy-simulation-1 Waiting
 Container deploy-core-1 Waiting
 Container deploy-console-1 Healthy
 Container deploy-core-1 Healthy
 Container deploy-simulation-1 Healthy
```

## candidate-build

UTC 2026-12-15T14:26:35.189453+00:00 · 13.125 秒 · passed · 退出码 0

```json
["docker", "compose", "-p", "e1c-candidate", "-f", ".tmp/member5-handoff/dec15/layout/deploy/compose.core.yml", "-f", ".tmp/member5-handoff/dec15/layout/deploy/compose.simulation.yml", "--progress", "plain", "build", "simulation"]
```

stdout

```text
#1 [internal] load local bake definitions
#1 reading from stdin 749B 0.0s done
#1 DONE 0.0s

#2 [internal] load build definition from Dockerfile
#2 transferring dockerfile: 633B 0.0s done
#2 DONE 0.1s

#3 [internal] load metadata for docker.io/library/python:3.13.2-slim-bookworm
#3 DONE 4.3s

#4 [internal] load .dockerignore
#4 transferring context: 2B done
#4 DONE 0.0s

#5 [1/5] FROM docker.io/library/python:3.13.2-slim-bookworm@sha256:6b3223eb4d93718828223966ad316909c39813dee3ee9395204940500792b740
#5 resolve docker.io/library/python:3.13.2-slim-bookworm@sha256:6b3223eb4d93718828223966ad316909c39813dee3ee9395204940500792b740 0.0s done
#5 DONE 0.0s

#6 [internal] load build context
#6 transferring context: 4.02kB done
#6 DONE 0.0s

#7 [2/5] WORKDIR /app
#7 CACHED

#8 [3/5] COPY requirements.txt ./
#8 CACHED

#9 [4/5] RUN python -m pip install --no-cache-dir -r requirements.txt && python -m pip check
#9 CACHED

#10 [5/5] COPY case.py service.py ./simulation/
#10 CACHED

#11 exporting to image
#11 exporting layers done
#11 exporting manifest sha256:e4712a2873c4234e867bac319b2d2a0963684e9aa8eaba1bdf4ae2d36e865202 0.0s done
#11 exporting config sha256:c0e67635e4bbd1f16da7907e1f81a6bf83beaee3ac6c891b756669880669ffd3 0.0s done
#11 exporting attestation manifest sha256:230e1317cc0c9cd133b9e017f84189303d9a47f218baef8109899c10acc693c5 0.0s done
#11 exporting manifest list sha256:b4806346c6742fef7f1c9f70f47912ad518a9507cf33573f0b1b55e34de055ce 0.0s done
#11 naming to docker.io/se-testing-lab/simulation:g0-185b0fc
#11 naming to docker.io/se-testing-lab/simulation:g0-185b0fc done
#11 unpacking to docker.io/se-testing-lab/simulation:g0-185b0fc done
#11 DONE 0.1s

#12 resolving provenance for metadata file
#12 DONE 0.0s
```

stderr

```text
Image se-testing-lab/simulation:g0-185b0fc Building
 Image se-testing-lab/simulation:g0-185b0fc Built
```

## candidate-up

UTC 2026-12-15T14:27:44.476943+00:00 · 26.969 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n$env:SC_SIMULATION_CONTEXT='../.tmp/member5-handoff/dec15/layout/app/deliverable/productservices/simulation'\n$env:SC_SIMULATION_IMAGE='se-testing-lab/simulation:g0-185b0fc'\n$s=(docker inspect deploy-simulation-1 | ConvertFrom-Json)[0]\nif ($s.Config.Labels.'com.docker.compose.project' -ne 'deploy' -or $s.Config.Labels.'com.docker.compose.service' -ne 'simulation' -or $s.Mounts.Count -ne 0) {throw 'Unexpected persistent simulation state'}\ndocker run --rm --network none --pull never --entrypoint python $env:SC_SIMULATION_IMAGE -m pip check\nif ($LASTEXITCODE) {throw 'Image failed dependency check'}\n$ids=@(docker ps --format '{{.ID}} {{.Names}}' | Where-Object {$_ -match ' (deploy-|sconnect-)' -and $_ -notmatch 'deploy-simulation-'})\n$compose=@('-f','deploy/compose.core.yml','-f','deploy/compose.simulation.yml')\ndocker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation\nif ($LASTEXITCODE) {\n $env:SC_SIMULATION_IMAGE=$s.Config.Image\n docker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation\n throw 'Candidate startup failed, attempted rollback'\n}\n$new=docker inspect -f '{{.Id}}' deploy-simulation-1\ndocker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation\nif ($LASTEXITCODE -or (docker inspect -f '{{.Id}}' deploy-simulation-1) -ne $new) {throw 'Repeat start changed container'}\n$now=@(docker ps --format '{{.ID}} {{.Names}}' | Where-Object {$_ -match ' (deploy-|sconnect-)' -and $_ -notmatch 'deploy-simulation-'})\nif (Compare-Object $ids $now) {throw 'Unrelated service changed'}\ndocker inspect -f '{{.Config.Image}} {{.State.Health.Status}} user={{.Config.User}} {{json .NetworkSettings.Ports}}' deploy-simulation-1\n'PASS 10 other service IDs preserved, simulation started twice with the same ID'"]
```

stdout

```text
No broken requirements found.
se-testing-lab/simulation:g0-185b0fc healthy user=10001:10001 {"8080/tcp":null}
PASS 10 other service IDs preserved, simulation started twice with the same ID
```

stderr

```text
WARNING: The directory '/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
 Container deploy-simulation-1 Recreate
 Container deploy-simulation-1 Recreated
 Container deploy-simulation-1 Starting
 Container deploy-simulation-1 Started
 Container deploy-simulation-1 Waiting
 Container deploy-simulation-1 Healthy
 Container deploy-simulation-1 Running
 Container deploy-simulation-1 Waiting
 Container deploy-simulation-1 Healthy
```

## candidate-status

UTC 2026-12-15T14:28:29.258849+00:00 · 6.922 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n$nodes=@('deploy-console-1','deploy-core-1','deploy-simulation-1','sconnect-postgres-1','sconnect-cassandra-1','sconnect-mailpit-1','sconnect-redis-1','sconnect-zookeeper-1','sconnect-kafka-1-1','sconnect-kafka-2-1','sconnect-kafka-3-1')\n$details=docker inspect @nodes | ConvertFrom-Json\nif ($LASTEXITCODE -ne 0 -or $details.Count -ne 11) { throw 'Missing container' }\nforeach ($item in $details) {\n $health=$item.State.Health.Status\n $ports=@($item.NetworkSettings.Ports.PSObject.Properties | ForEach-Object {$_.Value} | Where-Object { $_.HostPort })\n $addresses=@($ports | ForEach-Object {\"$($_.HostIp):$($_.HostPort)\"})\n \"$($item.Name) running=$($item.State.Running) health=$health oom=$($item.State.OOMKilled) restarts=$($item.RestartCount) published=$($addresses -join ',')\"\n if (-not $item.State.Running -or $item.State.OOMKilled -or ($health -and $health -ne 'healthy')) {throw 'Unhealthy container'}\n if (($ports | Where-Object {$_.HostIp -notin '127.0.0.1','::1'}) -or ($item.Name -eq '/deploy-simulation-1' -and $ports.Count)) { throw 'Unexpected port binding' }\n if ($item.Name -match '^/sconnect-kafka-') {\n  docker exec ($item.Name.TrimStart('/')) sh -c 'grep -Fx \"oom_kill 0\" /sys/fs/cgroup/memory.events && grep -Fx \"log.dirs=/var/lib/kafka/data\" /opt/kafka/config/server.properties'\n  if ($LASTEXITCODE) {throw 'Kafka verification failed'}\n }\n}\ndocker stats --no-stream --format '{{.Name}} CPU={{.CPUPerc}} memory={{.MemUsage}}' @nodes\ndocker exec deploy-core-1 sh -c 'head -3 /proc/meminfo; cat /proc/swaps'"]
```

stdout

```text
/deploy-console-1 running=True health= oom=False restarts=0 published=127.0.0.1:28100
/deploy-core-1 running=True health= oom=False restarts=0 published=127.0.0.1:28280
/deploy-simulation-1 running=True health=healthy oom=False restarts=0 published=
/sconnect-postgres-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28250
/sconnect-cassandra-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28253
/sconnect-mailpit-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28257,127.0.0.1:28258
/sconnect-redis-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28251
/sconnect-zookeeper-1 running=True health=healthy oom=False restarts=0 published=127.0.0.1:28252
/sconnect-kafka-1-1 running=True health= oom=False restarts=0 published=127.0.0.1:28254
oom_kill 0
log.dirs=/var/lib/kafka/data
/sconnect-kafka-2-1 running=True health= oom=False restarts=0 published=127.0.0.1:28255
oom_kill 0
log.dirs=/var/lib/kafka/data
/sconnect-kafka-3-1 running=True health= oom=False restarts=0 published=127.0.0.1:28256
oom_kill 0
log.dirs=/var/lib/kafka/data
deploy-console-1 CPU=0.00% memory=871.9MiB / 7.618GiB
deploy-core-1 CPU=27.39% memory=1.355GiB / 7.618GiB
deploy-simulation-1 CPU=0.00% memory=141.2MiB / 7.618GiB
sconnect-postgres-1 CPU=3.37% memory=69.84MiB / 1GiB
sconnect-cassandra-1 CPU=1.40% memory=1.461GiB / 1.75GiB
sconnect-mailpit-1 CPU=0.00% memory=19.28MiB / 192MiB
sconnect-redis-1 CPU=0.34% memory=15.09MiB / 192MiB
sconnect-zookeeper-1 CPU=0.16% memory=124.2MiB / 384MiB
sconnect-kafka-1-1 CPU=5.43% memory=461.1MiB / 1GiB
sconnect-kafka-2-1 CPU=10.65% memory=499.2MiB / 1GiB
sconnect-kafka-3-1 CPU=8.85% memory=524.4MiB / 1GiB
MemTotal:        7987880 kB
MemFree:          127824 kB
MemAvailable:    1790712 kB
Filename				Type		Size		Used		Priority
/dev/sdc                                partition	2097152		23960		-2
```

## candidate-java

UTC 2026-12-15T14:28:35.085344+00:00 · 17.687 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/check_client.ps1", "-ClientSource", ".tmp/member5-handoff/dec15/SimulationClient.java"]
```

stdout

```text
PASS synthetic 500 INTERNAL_ERROR, 500 UNKNOWN_CASE, 404 INTERNAL_ERROR rejected
HTTP 200 {"buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9991989968543008}],"caseId":"two-bus-20kv-v1","converged":true,"lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}
PASS real HTTP 200 fields and numeric references, HTTP 404 UNKNOWN_CASE
```

## candidate-core

UTC 2026-12-15T14:28:53.627278+00:00 · 12.047 秒 · passed · 退出码 0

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
deploy-simulation-1 CPU=0.01% memory=168.1MiB / 7.618GiB
```

## candidate-ready

UTC 2026-12-15T14:29:06.361117+00:00 · 3.14 秒 · passed · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/environment.ps1", "check"]
```

stdout

```text
NAME                  IMAGE                                  COMMAND                  SERVICE      CREATED              STATUS                        PORTS
deploy-console-1      se-testing-lab/builder:jdk25-node22    "/usr/local/bin/mvn-…"   console      2 days ago           Up 11 minutes                 127.0.0.1:28100->3001/tcp
deploy-core-1         se-testing-lab/builder:jdk25-node22    "/usr/local/bin/mvn-…"   core         2 days ago           Up 11 minutes                 127.0.0.1:28280->28280/tcp
deploy-simulation-1   se-testing-lab/simulation:g0-185b0fc   "waitress-serve --li…"   simulation   About a minute ago   Up About a minute (healthy)   8080/tcp
http://127.0.0.1:28280/api/noauth/setup/state => READY
http://127.0.0.1:28100/api/noauth/setup/state => READY
```
