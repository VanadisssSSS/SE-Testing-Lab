# 正式仿真服务复验命令与输出

仓库根执行，起始提交 `01f57e9d3148544207701ef80ac7019c584ee838`。每项列出 UTC 开始时间、耗时、工作区状态及退出码。参数使用 JSON 数组，本地路径替换为 `<repo>`、`<python>`，统一换行及行尾空白，空输出流省略。服务构建与检查均未设置 SC_SIMULATION_CONTEXT 或 SC_SIMULATION_IMAGE。

## build

UTC 2026-12-15T14:57:38.480882+00:00 · 13.437 秒 · 工作区干净 · 退出码 0

```json
["docker", "compose", "--progress", "plain", "-f", "deploy/compose.core.yml", "-f", "deploy/compose.simulation.yml", "build", "simulation"]
```

stdout

```text
#1 [internal] load local bake definitions
#1 reading from stdin 729B 0.0s done
#1 DONE 0.0s

#2 [internal] load build definition from Dockerfile
#2 DONE 0.0s

#2 [internal] load build definition from Dockerfile
#2 transferring dockerfile:
#2 transferring dockerfile: 633B 0.1s done
#2 DONE 0.4s

#3 [internal] load metadata for docker.io/library/python:3.13.2-slim-bookworm
#3 DONE 6.2s

#4 [internal] load .dockerignore
#4 transferring context: 2B done
#4 DONE 0.0s

#5 [internal] load build context
#5 transferring context: 4.02kB done
#5 DONE 0.0s

#6 [1/5] FROM docker.io/library/python:3.13.2-slim-bookworm@sha256:6b3223eb4d93718828223966ad316909c39813dee3ee9395204940500792b740
#6 resolve docker.io/library/python:3.13.2-slim-bookworm@sha256:6b3223eb4d93718828223966ad316909c39813dee3ee9395204940500792b740 0.0s done
#6 DONE 0.0s

#7 [3/5] COPY requirements.txt ./
#7 CACHED

#8 [4/5] RUN python -m pip install --no-cache-dir -r requirements.txt && python -m pip check
#8 CACHED

#9 [2/5] WORKDIR /app
#9 CACHED

#10 [5/5] COPY case.py service.py ./simulation/
#10 CACHED

#11 exporting to image
#11 exporting layers done
#11 exporting manifest sha256:112733971b176d53cce1bb883637d2b2216b3b452915a3a1b939f558a390a1e8 0.0s done
#11 exporting config sha256:a1299184ad84ac2f34ee8afbaacecbd68e204d5c31e8a829fcadaa2699ce5496
#11 exporting config sha256:a1299184ad84ac2f34ee8afbaacecbd68e204d5c31e8a829fcadaa2699ce5496 0.0s done
#11 exporting attestation manifest sha256:e3f87aa38f341d736d663710d554f50b33f4bbc1805592476cb7b0eab0d250b3 0.0s done
#11 exporting manifest list sha256:d4e2615a6325bb145ee07b3c61660dacdcaff01c787eb914c26e85633d357876 0.0s done
#11 naming to docker.io/se-testing-lab/simulation:sprint1 done
#11 unpacking to docker.io/se-testing-lab/simulation:sprint1 done
#11 DONE 0.2s

#12 resolving provenance for metadata file
#12 DONE 0.0s
```

stderr

```text
Image se-testing-lab/simulation:sprint1 Building
 Image se-testing-lab/simulation:sprint1 Built
```

## start

UTC 2026-12-15T14:58:32.037964+00:00 · 24.578 秒 · 工作区干净 · 退出码 0

```json
["pwsh", "-NoProfile", "-Command", "$ErrorActionPreference='Stop'\n$env:SC_SIMULATION_CONTEXT=$null\n$env:SC_SIMULATION_IMAGE=$null\n$env:COMPOSE_PROJECT_NAME=$null\n$env:PYTHONUTF8='1'\n$s=(docker inspect deploy-simulation-1 | ConvertFrom-Json)[0]\nif ($s.Config.Labels.'com.docker.compose.project' -ne 'deploy' -or $s.Config.Labels.'com.docker.compose.service' -ne 'simulation' -or $s.Mounts.Count -ne 0) {throw 'Unexpected persistent simulation state'}\n$target='se-testing-lab/simulation:sprint1'\n$actual=docker compose -f deploy/compose.core.yml -f deploy/compose.simulation.yml config --no-env-resolution --format json | ConvertFrom-Json\nif ($actual.name -ne 'deploy' -or $actual.services.simulation.image -ne $target -or $actual.services.simulation.build.context -ne (Resolve-Path 'app/deliverable/productservices/simulation').Path) {throw 'Default build path required'}\n\"PASS default simulation context and tag $target\"\ndocker run --rm --network none --pull never --entrypoint python $target -m pip check\nif ($LASTEXITCODE) {throw 'Image failed dependency check'}\n$ids=@(docker ps --format '{{.ID}} {{.Names}}' | Where-Object {$_ -match ' (deploy-|sconnect-)' -and $_ -notmatch 'deploy-simulation-'})\n$compose=@('-f','deploy/compose.core.yml','-f','deploy/compose.simulation.yml')\ndocker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation\nif ($LASTEXITCODE) {\n $env:SC_SIMULATION_IMAGE=$s.Config.Image\n docker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation\n throw 'Default image startup failed, attempted rollback'\n}\nif ((docker inspect -f '{{.Image}}' deploy-simulation-1) -ne (docker image inspect -f '{{.Id}}' $target)) {throw 'Image mismatch'}\n$new=docker inspect -f '{{.Id}}' deploy-simulation-1\ndocker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation\nif ($LASTEXITCODE -or (docker inspect -f '{{.Id}}' deploy-simulation-1) -ne $new) {throw 'Repeat start changed container'}\n$now=@(docker ps --format '{{.ID}} {{.Names}}' | Where-Object {$_ -match ' (deploy-|sconnect-)' -and $_ -notmatch 'deploy-simulation-'})\nif (Compare-Object $ids $now) {throw 'Unrelated service changed'}\ndocker inspect -f '{{.Config.Image}} {{.State.Health.Status}} user={{.Config.User}} {{json .NetworkSettings.Ports}}' deploy-simulation-1\n'PASS 10 other service IDs preserved, simulation started twice with the same ID'"]
```

stdout

```text
PASS default simulation context and tag se-testing-lab/simulation:sprint1
No broken requirements found.
se-testing-lab/simulation:sprint1 healthy user=10001:10001 {"8080/tcp":null}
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

## intake

UTC 2026-12-15T14:58:36.192841+00:00 · 1.609 秒 · 工作区干净 · 退出码 0

```json
["<python>", "-X", "utf8", "-B", "-c", "from pathlib import PurePosixPath, Path\nimport json, re, subprocess, hashlib, math\nsha='c27f9ad98a9a2b9a8c76a9cb32fc1770f7942616'\ndef git(*args): return subprocess.check_output(['git', *args])\ndef blob(p): return git('show',sha+':'+p)\ndef digest(data): return hashlib.sha256(data).hexdigest()\nbase='records/sprint-1/S1-b/'\ntoday=base+'20261215-g0/'\nprior=base+'20261214-http/'\nsessions='records/sprint-1/S1-review/20261214-dsh/sessions/'\nsrc='app/deliverable/productservices/simulation/'\nassert git('rev-parse',sha+'^{tree}')==git('rev-parse','185b0fc^{tree}')\nfor name in ['case.py','service.py','requirements.txt','Dockerfile']:\n    assert blob(src+name)==Path(src+name).read_bytes(),name\nprint('main tree matches #12 and all four default build inputs match main')\npaths=[today+n for n in ['README.md','case.txt','http.txt','docker.txt']]\nfor p in paths:\n    print(digest(blob(p)),p)\nfor n,count in [('case',2),('http',10)]:\n    s=blob(today+n+'.txt').decode()\n    assert 'exit=0' in s and f'Ran {count} tests' in s and s.strip().endswith('OK')\n    print(n,count,'passed')\nd=blob(today+'docker.txt').decode().splitlines()\nassert d[:2]==['health=healthy','exit=0']\nres=[v.split(' ',2) for v in d[2:] if v.startswith('/')]\nassert [(a,b) for a,b,_ in res]==[('/health','200'),('/simulate','200'),('/simulate','404')]\nhealth,ok,err=[json.loads(r[2]) for r in res]\nassert health['status']=='ok' and err['error']['code']=='UNKNOWN_CASE'\nassert ok['caseId']=='two-bus-20kv-v1' and ok['converged'] is True\nbuses={r['id']:r['voltagePu'] for r in ok['buses']}\nassert len(ok['buses'])==2 and abs(buses['BUS-SLACK']-1)<=1e-8 and abs(buses['BUS-LOAD']-0.9991989968543008)<=1e-8\nassert len(ok['lines'])==1 and ok['lines'][0]['id']=='LINE-1' and abs(ok['lines'][0]['loadingPercent']-30.162729307766934)<=1e-5\nprint('docker: healthy 200 200 404 UNKNOWN_CASE, G0 numeric checks passed')\noldlist=blob(prior+'evidence.sha256').decode().splitlines()\nassert len(oldlist)==17 and all(re.fullmatch('[0-9a-f]{64}  raw/.+',s) for s in oldlist)\nprint('historical raw manifest',len(oldlist),'entries, committed raw files:',len(git('ls-tree','-r','--name-only',sha,prior+'raw').splitlines()))\nfiles=json.loads(blob(sessions+'index.json'))\nassert len(files)==4\nfor row in files:\n    name=row['name']\n    assert PurePosixPath(name).name==name\n    content=blob(sessions+name)\n    result=digest(content)==row['sha256']\n    print('DSH',row.get('preset',row['role']),row['end'],'SHA256 match:',result)\n    assert result and row['end']=='completed'\n"]
```

stdout

```text
main tree matches #12 and all four default build inputs match main
c7f40aa8c1ee27a98d17639b7cc78cd60c2e72b342165a218862dab2c7c32991 records/sprint-1/S1-b/20261215-g0/README.md
c774b39dcd9e6640e2f815f5b1a2e6c18025cefeb63affacb660d7e2b573c374 records/sprint-1/S1-b/20261215-g0/case.txt
7779558f387b1fafa0a17af106a61108e9eee59f3a531c21fb1158918b9590c7 records/sprint-1/S1-b/20261215-g0/http.txt
d6cdfbdc054d88997f5298574008ce39f14edfac07782dccd502b5bc5d64f9b5 records/sprint-1/S1-b/20261215-g0/docker.txt
case 2 passed
http 10 passed
docker: healthy 200 200 404 UNKNOWN_CASE, G0 numeric checks passed
historical raw manifest 17 entries, committed raw files: 0
DSH test-engineer completed SHA256 match: True
DSH requirements-analyst completed SHA256 match: True
DSH developer completed SHA256 match: True
DSH 项目经理 completed SHA256 match: True
```

## service-tests

UTC 2026-12-15T14:58:54.839245+00:00 · 5.5 秒 · 工作区干净 · 退出码 0

```json
["docker", "run", "--rm", "--network", "none", "--read-only", "--tmpfs", "/tmp:rw,size=64m", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--pull", "never", "--cpus", "2", "--memory", "700m", "--workdir", "/suite", "--mount", "type=bind,src=<repo>\\app\\deliverable\\productservices\\simulation,dst=/suite/app/deliverable/productservices/simulation,readonly", "--entrypoint", "python", "se-testing-lab/simulation:sprint1", "-B", "-m", "unittest", "-v", "app.deliverable.productservices.simulation.tests.case.test_case", "app.deliverable.productservices.simulation.tests.http.test_service"]
```

stderr

```text
test_fixed_case_matches_independent_analytic_reference (app.deliverable.productservices.simulation.tests.case.test_case.FixedCaseTests.test_fixed_case_matches_independent_analytic_reference) ... ok
test_two_runs_return_the_same_values (app.deliverable.productservices.simulation.tests.case.test_case.FixedCaseTests.test_two_runs_return_the_same_values) ... ok
test_distinguishes_non_convergence (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_distinguishes_non_convergence) ... ok
test_health (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_health) ... ok
test_rejects_invalid_fields_and_types (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_rejects_invalid_fields_and_types) ... ok
test_rejects_malformed_json (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_rejects_malformed_json) ... ok
test_rejects_non_finite_solver_output (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_rejects_non_finite_solver_output) ... ok
test_rejects_oversized_body (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_rejects_oversized_body) ... ok
test_rejects_unknown_case (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_rejects_unknown_case) ... ok
test_rejects_unsupported_media_type (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_rejects_unsupported_media_type) ... ok
test_sanitizes_internal_failure (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_sanitizes_internal_failure) ... ok
test_success_returns_real_calculation (app.deliverable.productservices.simulation.tests.http.test_service.SimulationServiceTests.test_success_returns_real_calculation) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.940s

OK
```

## resources

UTC 2026-12-15T14:59:11.426205+00:00 · 6.86 秒 · 工作区干净 · 退出码 0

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
deploy-console-1 CPU=0.00% memory=851.7MiB / 7.618GiB
deploy-core-1 CPU=22.44% memory=1.305GiB / 7.618GiB
deploy-simulation-1 CPU=0.01% memory=128.5MiB / 7.618GiB
sconnect-postgres-1 CPU=0.00% memory=61.98MiB / 1GiB
sconnect-cassandra-1 CPU=1.41% memory=1.453GiB / 1.75GiB
sconnect-mailpit-1 CPU=0.00% memory=17.79MiB / 192MiB
sconnect-redis-1 CPU=0.27% memory=12.4MiB / 192MiB
sconnect-zookeeper-1 CPU=0.11% memory=118.9MiB / 384MiB
sconnect-kafka-1-1 CPU=3.44% memory=450.3MiB / 1GiB
sconnect-kafka-2-1 CPU=6.69% memory=507.9MiB / 1GiB
sconnect-kafka-3-1 CPU=4.65% memory=523.7MiB / 1GiB
MemTotal:        7987880 kB
MemFree:          168068 kB
MemAvailable:    1687456 kB
Filename				Type		Size		Used		Priority
/dev/sdc                                partition	2097152		38036		-2
```

## internal

UTC 2026-12-15T14:59:26.099966+00:00 · 12.047 秒 · 工作区干净 · 退出码 0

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
deploy-simulation-1 CPU=0.00% memory=129.8MiB / 7.618GiB
```

## java

UTC 2026-12-15T14:59:38.745332+00:00 · 16.235 秒 · 工作区干净 · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/check_client.ps1", "-ClientSource", "../dec15/SimulationClient.java"]
```

stdout

```text
PASS synthetic 500 INTERNAL_ERROR, 500 UNKNOWN_CASE, 404 INTERNAL_ERROR rejected
HTTP 200 {"buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9991989968543008}],"caseId":"two-bus-20kv-v1","converged":true,"lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}
PASS real HTTP 200 fields and numeric references, HTTP 404 UNKNOWN_CASE
```

## replication

UTC 2026-12-15T14:59:46.707810+00:00 · 7.328 秒 · 工作区干净 · 退出码 0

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

## ready

UTC 2026-12-15T14:59:55.561822+00:00 · 3.25 秒 · 工作区干净 · 退出码 0

```json
["pwsh", "-NoProfile", "-File", "deploy/environment.ps1", "check"]
```

stdout

```text
NAME                  IMAGE                                 COMMAND                  SERVICE      CREATED              STATUS                        PORTS
deploy-console-1      se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   console      2 days ago           Up 42 minutes                 127.0.0.1:28100->3001/tcp
deploy-core-1         se-testing-lab/builder:jdk25-node22   "/usr/local/bin/mvn-…"   core         2 days ago           Up 42 minutes                 127.0.0.1:28280->28280/tcp
deploy-simulation-1   se-testing-lab/simulation:sprint1     "waitress-serve --li…"   simulation   About a minute ago   Up About a minute (healthy)   8080/tcp
http://127.0.0.1:28280/api/noauth/setup/state => READY
http://127.0.0.1:28100/api/noauth/setup/state => READY
```

## deploy-tests

UTC 2026-12-15T15:00:15.738017+00:00 · 9.89 秒 · 工作区干净 · 退出码 0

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
Ran 17 tests in 9.228s

OK
```

## capture-tests

UTC 2026-12-15T15:00:26.309081+00:00 · 1.391 秒 · 工作区干净 · 退出码 0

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
Ran 4 tests in 0.638s

OK
```
