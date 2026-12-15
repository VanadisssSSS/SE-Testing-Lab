# 数据保护和分区核对记录

基线 `541fa5d`。从仓库根执行，记录 UTC 开始时间、耗时、退出码、参数数组及输出。`<python>` 指本机 Python，`<script>` 为紧随其后代码块的完整内容。空输出流省略。未对服务执行重置、停机或数据写入。

## storage

UTC 2026-12-15T15:15:22.207839+00:00 · 15.625 秒 · 工作区干净 · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "<script>"]
```

```powershell
$ErrorActionPreference='Stop'
foreach ($project in 'sconnect','sconnect_dev','sconnect-stack') {
    $label = "label=com.docker.compose.project=$project"
    $containers = @(docker ps -aq --filter $label)
    if ($LASTEXITCODE) { throw 'Container query failed' }
    $volumes = @(docker volume ls -q --filter $label)
    if ($LASTEXITCODE) { throw 'Volume query failed' }
    $networks = @(docker network ls -q --filter $label)
    if ($LASTEXITCODE) { throw 'Network query failed' }
    "$project containers=$($containers.Count) volumes=$($volumes.Count) networks=$($networks.Count)"
    $volumes | Sort-Object
}
foreach ($i in 1..3) {
    $name = "sconnect-kafka-$i-1"
    $metadata = docker inspect -f '{{.State.Status}} {{.State.OOMKilled}} {{.RestartCount}} {{.State.StartedAt}} {{range .Mounts}}{{if eq .Destination "/var/lib/kafka/data"}}{{.Name}}{{end}}{{end}}' $name
    if ($LASTEXITCODE) { throw 'Cannot inspect broker' }
    "$name status, oom, restarts, started, volume: $metadata"
    if (-not $metadata.EndsWith(" sconnect_kafkadata$i")) {throw 'Unexpected mount'}
    $changes = docker diff $name
    if ($LASTEXITCODE) { throw 'Cannot inspect writable layer' }
    if ($changes -match '^[AC] /tmp/kafka-logs/meta\.properties$') {throw 'Legacy Kafka data detected'}
    docker exec $name sh -c 'grep -Fx "log.dirs=/var/lib/kafka/data" /opt/kafka/config/server.properties && test -s /var/lib/kafka/data/meta.properties && grep -Fx "oom_kill 0" /sys/fs/cgroup/memory.events'
    if ($LASTEXITCODE) { throw 'Log directory or memory check failed' }
}
docker stats --no-stream --format '{{.Name}} {{.MemUsage}}' sconnect-kafka-1-1 sconnect-kafka-2-1 sconnect-kafka-3-1
if ($LASTEXITCODE) {throw 'Cannot read memory stats'}
```

stdout

```text
sconnect containers=9 volumes=6 networks=1
sconnect_cassandradata
sconnect_kafkadata1
sconnect_kafkadata2
sconnect_kafkadata3
sconnect_pgdata
sconnect_zookeeperdata
sconnect_dev containers=0 volumes=0 networks=0
sconnect-stack containers=0 volumes=0 networks=0
sconnect-kafka-1-1 status, oom, restarts, started, volume: running false 0 2026-12-15T14:16:58.770360061Z sconnect_kafkadata1
log.dirs=/var/lib/kafka/data
oom_kill 0
sconnect-kafka-2-1 status, oom, restarts, started, volume: running false 0 2026-12-15T14:16:59.014238841Z sconnect_kafkadata2
log.dirs=/var/lib/kafka/data
oom_kill 0
sconnect-kafka-3-1 status, oom, restarts, started, volume: running false 0 2026-12-15T14:16:59.30330442Z sconnect_kafkadata3
log.dirs=/var/lib/kafka/data
oom_kill 0
sconnect-kafka-1-1 467.6MiB / 1GiB
sconnect-kafka-2-1 503.2MiB / 1GiB
sconnect-kafka-3-1 539.4MiB / 1GiB
```

## replicas

UTC 2026-12-15T15:15:23.002634+00:00 · 4.454 秒 · 工作区干净 · 退出码 0

```json
["docker", "run", "--rm", "--pull", "never", "--network", "sconnect_net", "--memory", "280m", "-e", "KAFKA_HEAP_OPTS=-Xms16m -Xmx96m -XX:ActiveProcessorCount=2", "--entrypoint", "/bin/bash", "apache/kafka:3.9.0", "-c", "<script>"]
```

```bash
set -euo pipefail
/opt/kafka/bin/kafka-topics.sh --bootstrap-server kafka-1:29092 --describe |
awk '
/PartitionCount:/ { topics++ }
/Partition: / {
    leader = replicas = isr = ""
    for (i=1;i<=NF;i++) {
        if ($i=="Leader:") leader=$(i+1)
        if ($i=="Replicas:") replicas=$(i+1)
        if ($i=="Isr:") isr=$(i+1)
    }
    p++
    if (leader !~ /^[123]$/) noleader++
    if (replicas !~ /^[123](,[123])*$/) { invalid++; next }
    rf=split(replicas,a,",")
    if (rf==1) {
        single++
        owned[a[1]]++
        if (leader!=a[1]) invalid++
    } else if (rf==3) {
        triple++
        if (a[1]==a[2] || a[1]==a[3] || a[2]==a[3]) invalid++
    } else other++
    if (isr !~ /^[123](,[123])*$/ || split(isr,b,",")!=rf) { partial++; next }
    for (j=1;j<=rf;j++) {
        if (!index(","isr",",","a[j]",")) {partial++; break}
    }
}
END {
    print "topics="topics+0, "partitions="p+0, "RF1="single+0, "RF3="triple+0, "other="other+0
    print "missingLeader="noleader+0, "replicaSetMismatch="partial+0, "invalid="invalid+0
    for (k=1;k<=3;k++) print "broker="k, "soleReplicaPartitions="owned[k]+0
    if (!p || invalid || noleader || partial || p!=single+triple+other) exit 1
}'
```

stdout

```text
topics=219 partitions=313 RF1=263 RF3=50 other=0
missingLeader=0 replicaSetMismatch=0 invalid=0
broker=1 soleReplicaPartitions=87
broker=2 soleReplicaPartitions=76
broker=3 soleReplicaPartitions=100
```

## crosscheck

UTC 2026-12-15T15:16:07.229645+00:00 · 3.0 秒 · 工作区干净 · 退出码 0

```json
["<python>", "-X", "utf8", "-B", "-c", "<script>"]
```

```python
import collections, re, subprocess
args = [
    "docker", "run", "--rm", "--pull", "never", "--network", "sconnect_net",
    "--memory", "280m", "-e", "KAFKA_HEAP_OPTS=-Xms16m -Xmx96m -XX:ActiveProcessorCount=2",
    "--entrypoint", "/opt/kafka/bin/kafka-topics.sh", "apache/kafka:3.9.0",
    "--bootstrap-server", "kafka-2:29092", "--describe",
]
out = subprocess.run(args, timeout=75, check=True, capture_output=True, encoding="utf-8").stdout
sole = collections.Counter()
seen = set()
full = 0
for line in out.splitlines():
    if "Partition: " not in line:
        continue
    row = dict(field.strip().split(":",1) for field in line.split("\t") if ":" in field)
    key = (row["Topic"].strip(), int(row["Partition"]))
    assert key not in seen
    seen.add(key)
    rf = frozenset(map(int,row["Replicas"].split(",")))
    assert int(row["Leader"]) in rf
    assert rf == frozenset(map(int,row["Isr"].split(",")))
    if len(rf)==1:
        sole.update(rf)
    elif rf == {1,2,3}:
        full+=1
    else:
        raise ValueError("Unexpected assignment")
print("topics",len({k[0] for k in seen}), "partitions",len(seen), "RF3",full, "RF1 by broker", dict(sorted(sole.items())))
assert len(seen)==313 and full==50 and sole=={1:87,2:76,3:100}
print("PASS independent snapshot comparison")
```

stdout

```text
topics 219 partitions 313 RF3 50 RF1 by broker {1: 87, 2: 76, 3: 100}
PASS independent snapshot comparison
```

## guide

UTC 2026-12-15T15:16:51.621853+00:00 · 9.266 秒 · 含指南修改 · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "<script>"]
```

```powershell
$ErrorActionPreference='Stop'
$text=Get-Content deploy/README.md -Raw -Encoding utf8
$block=[regex]::Match($text,'(?s)### 数据保护范围.*?`{3}powershell\s+(.+?)`{3}').Groups[1].Value
if (-not $block) { throw 'Missing command block' }
$tokens=$null
$errors=$null
$tree=[System.Management.Automation.Language.Parser]::ParseInput($block, [ref]$tokens, [ref]$errors)
if ($errors.Count) { throw 'PowerShell parse errors' }
$commands=$tree.FindAll({param($node) $node -is [System.Management.Automation.Language.CommandAst]}, $true)
if ($commands.Count -ne 5) {throw 'Unexpected command count'}
foreach ($cmd in $commands) {
  if ($cmd.Extent.Text -notmatch '^(docker (context show|ps -a --filter|volume ls --filter|network ls --filter)|Write-Host )') {throw 'Unexpected operation'}
}
"PASS read-only command syntax"
docker context show
foreach ($project in 'sconnect', 'sconnect_dev', 'sconnect-stack', 'deploy') {
    $label = "label=com.docker.compose.project=$project"
    Write-Host $project
    docker ps -a --filter $label --format '{{.Names}} {{.Status}}'
    if ($LASTEXITCODE) {throw 'Container query failed'}
    docker volume ls --filter $label --format '{{.Name}}'
    if ($LASTEXITCODE) {throw 'Volume query failed'}
    docker network ls --filter $label --format '{{.Name}}'
    if ($LASTEXITCODE) {throw 'Network query failed'}
}
```

stdout

```text
PASS read-only command syntax
desktop-linux
sconnect
sconnect-kafka-2-1 Up 59 minutes
sconnect-kafka-3-1 Up 59 minutes
sconnect-kafka-1-1 Up 59 minutes
sconnect-cassandra-init-1 Exited (0) 2 days ago
sconnect-postgres-1 Up 59 minutes (healthy)
sconnect-redis-1 Up 59 minutes (healthy)
sconnect-zookeeper-1 Up 59 minutes (healthy)
sconnect-cassandra-1 Up 59 minutes (healthy)
sconnect-mailpit-1 Up 59 minutes (healthy)
sconnect_cassandradata
sconnect_kafkadata1
sconnect_kafkadata2
sconnect_kafkadata3
sconnect_pgdata
sconnect_zookeeperdata
sconnect_net
sconnect_dev
sconnect-stack
deploy
deploy-simulation-1 Up 18 minutes (healthy)
deploy-core-1 Up 59 minutes
deploy-console-1 Up 59 minutes
deploy_console-modules
deploy_maven-cache
deploy_pnpm-cache
deploy_default
```

## unit

UTC 2026-12-15T15:16:59.882766+00:00 · 10.219 秒 · 含指南修改 · 退出码 0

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
Ran 17 tests in 9.418s

OK
```
