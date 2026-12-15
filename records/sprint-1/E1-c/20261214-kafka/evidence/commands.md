# Kafka 恢复后的命令与输出

运行基线为 `6571b22` 加工作区改动。各项按检查目的排列，时间为采集开始时的 UTC 时间。命令参数以 JSON 数组展示，`<python>` 代表本机 Python。容器标识仅保留短标识，集群标识和临时主题随机后缀已替换。

## diagnosis

UTC 2026-12-14T12:59:05.640532+00:00 · 5.391 秒 · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n$logs=wsl.exe -d docker-desktop -u root -- dmesg --color=never 2>$null\nforeach ($old in @('45b39859058b','8258fc6309cc','936df0cf6982')) {\n $row=$logs | Where-Object {$_ -match 'oom-kill:constraint=CONSTRAINT_MEMCG' -and $_ -match $old -and $_ -match 'task=java'} | Select-Object -Last 1\n if (-not $row) {throw \"No matching memory event for $old\"}\n $row -replace '([0-9a-f]{12})[0-9a-f]{52}','$1'\n $snapshot=(docker image inspect \"local/sconnect-kafka-backup:oom-$old\" | ConvertFrom-Json)[0]\n if (-not $snapshot) {throw \"Missing snapshot\"}\n $snapshot.Config.Env | Where-Object { $_ -match '^KAFKA_NODE_ID=' }\n \"image overrides for heap/log directory: \"+@($snapshot.Config.Env | Where-Object { $_ -match '^KAFKA_(HEAP_OPTS|LOG_DIRS)=' }).Count\n}\ndocker run --rm --pull never --network none --entrypoint sh apache/kafka:3.9.0 -c 'grep -nE \"KAFKA_HEAP_OPTS|Xms|Xmx\" /opt/kafka/bin/kafka-server-start.sh'\nif ($LASTEXITCODE) {throw \"Failed to read original start script\"}"]
```

stdout

```text
[10870.622895] oom-kill:constraint=CONSTRAINT_MEMCG,nodemask=(null),cpuset=45b39859058b,mems_allowed=0,oom_memcg=/docker/45b39859058b,task_memcg=/docker/45b39859058b,task=java,pid=3317,uid=1000
KAFKA_NODE_ID=1
image overrides for heap/log directory: 0
[12877.809095] oom-kill:constraint=CONSTRAINT_MEMCG,nodemask=(null),cpuset=8258fc6309cc,mems_allowed=0,oom_memcg=/docker/8258fc6309cc,task_memcg=/docker/8258fc6309cc,task=java,pid=4158,uid=1000
KAFKA_NODE_ID=2
image overrides for heap/log directory: 0
[10883.927312] oom-kill:constraint=CONSTRAINT_MEMCG,nodemask=(null),cpuset=936df0cf6982,mems_allowed=0,oom_memcg=/docker/936df0cf6982,task_memcg=/docker/936df0cf6982,task=java,pid=4339,uid=1000
KAFKA_NODE_ID=3
image overrides for heap/log directory: 0
28:if [ "x$KAFKA_HEAP_OPTS" = "x" ]; then
29:    export KAFKA_HEAP_OPTS="-Xmx1G -Xms1G"
```

## memory

UTC 2026-12-14T12:58:20.184588+00:00 · 13.985 秒 · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "docker ps -a --format '{{.Names}} {{.Status}}'\ndocker stats --no-stream --format '{{.Name}} {{.MemUsage}} {{.CPUPerc}}'\ndocker exec deploy-core-1 sh -c 'head -3 /proc/meminfo; cat /proc/swaps'\nforeach ($i in 1..3) {\n $name=\"sconnect-kafka-$i-1\"\n docker inspect -f '{{.Name}} {{.State.Status}} oom={{.State.OOMKilled}} restart={{.RestartCount}} start={{.State.StartedAt}}' $name\n docker exec $name sh -c 'grep -E \"^(node.id|log.dirs)=\" /opt/kafka/config/server.properties; tr \"\\000\" \"\\n\" < /proc/1/cmdline | grep -E \"^-Xm[sx]|^-XX:ActiveProcessorCount\"; cat /sys/fs/cgroup/memory.events'\n if ($LASTEXITCODE) { throw \"Broker check failed\" }\n}\nGet-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory | Format-List"]
```

stdout

```text
sconnect-kafka-2-1 Up 2 minutes
sconnect-kafka-3-1 Up 2 minutes
sconnect-kafka-1-1 Up 2 minutes
deploy-simulation-1 Up 27 minutes (healthy)
deploy-core-1 Up 26 hours
sconnect-cassandra-init-1 Exited (0) 27 hours ago
sconnect-postgres-1 Up 27 hours (healthy)
sconnect-redis-1 Up 27 hours (healthy)
sconnect-zookeeper-1 Up 27 hours (healthy)
sconnect-cassandra-1 Up 27 hours (healthy)
sconnect-mailpit-1 Up 27 hours (healthy)
deploy-console-1 Up 27 hours
sconnect-kafka-2-1 441.9MiB / 1GiB 6.65%
sconnect-kafka-3-1 578.6MiB / 1GiB 11.04%
sconnect-kafka-1-1 378.9MiB / 1GiB 8.14%
deploy-simulation-1 139.5MiB / 7.618GiB 0.01%
deploy-core-1 2.028GiB / 7.618GiB 24.38%
sconnect-postgres-1 96.85MiB / 1GiB 0.00%
sconnect-redis-1 15.95MiB / 192MiB 0.30%
sconnect-zookeeper-1 135.3MiB / 384MiB 49.14%
sconnect-cassandra-1 1.375GiB / 1.75GiB 4.04%
sconnect-mailpit-1 24.3MiB / 192MiB 0.00%
deploy-console-1 469.8MiB / 7.618GiB 0.00%
MemTotal:        7987876 kB
MemFree:           84544 kB
MemAvailable:    1434196 kB
Filename				Type		Size		Used		Priority
/dev/sdc                                partition	2097152		2097132		-2
/sconnect-kafka-1-1 running oom=false restart=0 start=2026-12-14T12:55:51.261843048Z
node.id=1
log.dirs=/var/lib/kafka/data
-Xms128m
-Xmx384m
-XX:ActiveProcessorCount=2
low 0
high 0
max 0
oom 0
oom_kill 0
oom_group_kill 0
/sconnect-kafka-2-1 running oom=false restart=0 start=2026-12-14T12:55:51.475183231Z
node.id=2
log.dirs=/var/lib/kafka/data
-Xms128m
-Xmx384m
-XX:ActiveProcessorCount=2
low 0
high 0
max 0
oom 0
oom_kill 0
oom_group_kill 0
/sconnect-kafka-3-1 running oom=false restart=0 start=2026-12-14T12:55:50.991142974Z
node.id=3
log.dirs=/var/lib/kafka/data
-Xms128m
-Xmx384m
-XX:ActiveProcessorCount=2
low 0
high 0
max 0
oom 0
oom_kill 0
oom_group_kill 0

TotalVisibleMemorySize : 16492280
FreePhysicalMemory     : 644552
```

## message

UTC 2026-12-14T12:57:03.015644+00:00 · 10.891 秒 · 退出码 0

```json
["docker", "run", "--rm", "--pull", "never", "--memory", "288m", "--network", "sconnect_net", "-e", "KAFKA_HEAP_OPTS=-Xms16m -Xmx96m -XX:ActiveProcessorCount=2", "--entrypoint", "/bin/bash", "apache/kafka:3.9.0", "-c", "set -euo pipefail\ncd /opt/kafka/bin\n./kafka-metadata-quorum.sh --bootstrap-server kafka-1:29092 describe --status\ntopic=\"e1c-check-$(cat /proc/sys/kernel/random/uuid)\"\n./kafka-topics.sh --bootstrap-server kafka-1:29092 --create --topic \"$topic\" --partitions 1 --replication-factor 3 --config retention.ms=60000\ncleanup() {\n  ./kafka-topics.sh --bootstrap-server kafka-3:29092 --delete --topic \"$topic\" && echo \"Deleted own temporary topic $topic\"\n}\ntrap cleanup EXIT\ndetails=\"$(./kafka-topics.sh --bootstrap-server kafka-2:29092 --topic \"$topic\" --describe)\"\necho \"$details\"\necho \"$details\" | grep -Eq 'Isr: [123],[123],[123]'\nprintf '%s\\n' \"$topic\" | ./kafka-console-producer.sh --bootstrap-server kafka-1:29092 --topic \"$topic\" --producer-property acks=all --producer-property max.block.ms=15000 --producer-property request.timeout.ms=10000 --producer-property delivery.timeout.ms=20000\nreceived=\"$(./kafka-console-consumer.sh --bootstrap-server kafka-2:29092 --topic \"$topic\" --partition 0 --offset earliest --max-messages 1 --timeout-ms 20000)\"\ntest \"$received\" = \"$topic\"\necho \"PASS one message round trip with acks=all on RF3\""]
```

stdout

```text
ClusterId:              <cluster-id>
LeaderId:               2
LeaderEpoch:            806
HighWatermark:          18360
MaxFollowerLag:         0
MaxFollowerLagTimeMs:   418
CurrentVoters:          [{"id": 1, "directoryId": null, "endpoints": ["CONTROLLER://kafka-1:29093"]}, {"id": 2, "directoryId": null, "endpoints": ["CONTROLLER://kafka-2:29093"]}, {"id": 3, "directoryId": null, "endpoints": ["CONTROLLER://kafka-3:29093"]}]
CurrentObservers:       []
Created topic e1c-check-<uuid>.
Topic: e1c-check-<uuid>	TopicId: <topic-id>	PartitionCount: 1	ReplicationFactor: 3	Configs: min.insync.replicas=2,retention.ms=60000
	Topic: e1c-check-<uuid>	Partition: 0	Leader: 2	Replicas: 2,3,1	Isr: 2,3,1	Elr: 	LastKnownElr:
PASS one message round trip with acks=all on RF3
Deleted own temporary topic e1c-check-<uuid>
```

stderr

```text
Processed a total of 1 messages
```

## replication

UTC 2026-12-14T12:57:49.380523+00:00 · 5.609 秒 · 退出码 0

```json
["docker", "run", "--rm", "--pull", "never", "--memory", "288m", "--network", "sconnect_net", "-e", "KAFKA_HEAP_OPTS=-Xms16m -Xmx96m -XX:ActiveProcessorCount=2", "--entrypoint", "/bin/bash", "apache/kafka:3.9.0", "-c", "set -euo pipefail\ncd /opt/kafka/bin\n./kafka-topics.sh --bootstrap-server kafka-3:29092 --describe > /tmp/partitions.txt\nawk '/PartitionCount:/ {topics++} /Partition: / {p++; for (i=1;i<=NF;i++) { if ($i==\"Leader:\" && $(i+1) !~ /^[123]$/) missing++; if ($i==\"Replicas:\") rf=split($(i+1),r,\",\"); if ($i==\"Isr:\") {isr=split($(i+1),s,\",\"); if (rf!=isr) under++; if (rf==3 && isr==3) triples++} } } END{ print \"topics=\"topics+0, \"partitions=\"p+0, \"leader_unavailable=\"missing+0, \"under_replicated=\"under+0, \"synchronized_RF3=\"triples+0; if(!p || missing || under) exit 1}' /tmp/partitions.txt\nif grep -q 'e1c-check-<uuid>' /tmp/partitions.txt; then exit 1; fi\necho \"Temporary topic absent\"\n./kafka-consumer-groups.sh --bootstrap-server kafka-2:29092 --list --state | awk 'NR>1 {if ($2==\"Stable\") stable++; n++} END {print \"consumer_groups=\"n+0,\"stable=\"stable+0}'\n./kafka-metadata-quorum.sh --bootstrap-server kafka-1:29092 describe --status | grep -E 'LeaderId|MaxFollowerLag:'"]
```

stdout

```text
topics=219 partitions=313 leader_unavailable=0 under_replicated=0 synchronized_RF3=50
Temporary topic absent
consumer_groups=88 stable=88
LeaderId:               2
MaxFollowerLag:         0
```

## replica-count

UTC 2026-12-14T12:58:33.593483+00:00 · 2.813 秒 · 退出码 0

```json
["docker", "run", "--rm", "--pull", "never", "--memory", "288m", "--network", "sconnect_net", "-e", "KAFKA_HEAP_OPTS=-Xms16m -Xmx96m -XX:ActiveProcessorCount=2", "--entrypoint", "/bin/bash", "apache/kafka:3.9.0", "-c", "set -euo pipefail\ncd /opt/kafka/bin\n./kafka-topics.sh --bootstrap-server kafka-2:29092 --describe | awk '/Partition: / {for(i=1;i<=NF;i++) {if($i==\"Replicas:\") {rf=split($(i+1),r,\",\"); count[rf]++} if($i==\"Isr:\") {isr=split($(i+1),s,\",\"); if(rf!=isr) under++} }} END{for (a in count) print \"replication_factor=\"a, \"partitions=\"count[a];print \"under_replicated=\"under+0; if(under) exit 1}'"]
```

stdout

```text
replication_factor=1 partitions=263
replication_factor=3 partitions=50
under_replicated=0
```

## ready

UTC 2026-12-14T12:57:08.665969+00:00 · 5.562 秒 · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/environment.ps1", "check"]
```

stdout

```text
NAME                  IMAGE                                        COMMAND                  SERVICE      CREATED          STATUS                    PORTS
deploy-console-1      se-testing-lab/builder:jdk25-node22          "/usr/local/bin/mvn-…"   console      27 hours ago     Up 27 hours               127.0.0.1:28100->3001/tcp
deploy-core-1         se-testing-lab/builder:jdk25-node22          "/usr/local/bin/mvn-…"   core         26 hours ago     Up 26 hours               127.0.0.1:28280->28280/tcp
deploy-simulation-1   se-testing-lab/simulation:verified-e76c589   "waitress-serve --li…"   simulation   26 minutes ago   Up 26 minutes (healthy)   8080/tcp
http://127.0.0.1:28280/api/noauth/setup/state => READY
http://127.0.0.1:28100/api/noauth/setup/state => READY
```

## simulation

UTC 2026-12-14T12:57:12.850923+00:00 · 39.0 秒 · 退出码 0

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
deploy-simulation-1 CPU=0.01% memory=137.5MiB / 7.618GiB
```

## deploy-tests

UTC 2026-12-14T12:57:15.924116+00:00 · 29.546 秒 · 退出码 0

```json
["<python>", "-B", "-m", "unittest", "discover", "-s", "deploy/tests", "-v"]
```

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
Ran 12 tests in 24.727s

OK
```

## recheck

UTC 2026-12-14T13:00:29.037487+00:00 · 10.219 秒 · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n$nodes=@('sconnect-kafka-1-1','sconnect-kafka-2-1','sconnect-kafka-3-1')\ndocker stats --no-stream --format '{{.Name}} {{.MemUsage}}' @nodes\nif ($LASTEXITCODE) {throw \"Stats unavailable\"}\nforeach ($name in $nodes) {\n $meta=(docker inspect $name | ConvertFrom-Json)[0]\n $age=[Math]::Floor(([datetime]::UtcNow-([datetime]$meta.State.StartedAt).ToUniversalTime()).TotalSeconds)\n \"$name running=$($meta.State.Running) age_seconds=$age oom=$($meta.State.OOMKilled) restarts=$($meta.RestartCount)\"\n if (-not $meta.State.Running -or $meta.State.OOMKilled -or $meta.RestartCount -ne 0) {throw \"Unstable broker\"}\n docker exec $name sh -c 'grep \"^oom\" /sys/fs/cgroup/memory.events; grep -Fx \"oom_kill 0\" /sys/fs/cgroup/memory.events >/dev/null'\n if ($LASTEXITCODE) {throw \"Unexpected memory event\"}\n}\ndocker exec deploy-core-1 sh -c 'head -3 /proc/meminfo; cat /proc/swaps'"]
```

stdout

```text
sconnect-kafka-1-1 380.9MiB / 1GiB
sconnect-kafka-2-1 444.6MiB / 1GiB
sconnect-kafka-3-1 583.8MiB / 1GiB
sconnect-kafka-1-1 running=True age_seconds=282 oom=False restarts=0
oom 0
oom_kill 0
oom_group_kill 0
sconnect-kafka-2-1 running=True age_seconds=284 oom=False restarts=0
oom 0
oom_kill 0
oom_group_kill 0
sconnect-kafka-3-1 running=True age_seconds=286 oom=False restarts=0
oom 0
oom_kill 0
oom_group_kill 0
MemTotal:        7987876 kB
MemFree:          111624 kB
MemAvailable:    1423220 kB
Filename				Type		Size		Used		Priority
/dev/sdc                                partition	2097152		2097080		-2
```
