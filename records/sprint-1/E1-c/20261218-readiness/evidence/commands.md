# 控制台部署复验 · 执行记录

2026-12-18，北京时间。命令从仓库根执行，原始命令与双路输出保存在本地 raw 目录。下列内容省略本机路径和堆栈。

## 如何复跑

部署测试使用 PowerShell 7 和 Docker Compose CLI，不需要运行 Docker 引擎。启动对照用 [compare.py](compare.py)，启动信号由模拟命令产生，数据接口使用回环地址。

浏览器对照需本机有 Chrome 和提交 c049f1f。将 [route.mjs](route.mjs) 复制到独立空目录，在该目录安装下列依赖。脚本在自身目录旁建立临时源码目录，不在原控制台中安装依赖。

```shell
npm install --ignore-scripts --no-audit --no-fund --legacy-peer-deps --save-exact axios@1.19.0 vue@3.5.41 pinia@4.0.3 vue-router@5.2.0 vite@8.2.2 playwright@1.66.0
node route.mjs "<仓库根目录>"
```

本机 Vite 和 Playwright 由 M5LIB 指向既有的同版本 node_modules。复跑时若已在脚本所在目录安装，保持该变量未设置。脚本对照基线配置和当前工作区 compose.core.yml。平台外壳、鉴权状态和 HTTP 状态服务使用替身。

## red

修复前 7 项失败。配置中缺少前缀，up 未查询状态，check 没有重试。另有 3 项涉及尚未提供的超时参数，1 项涉及初始状态日志格式。

13:51:16 开始，耗时 10.835 秒，退出码 1。

```text
python -B -m unittest discover -s deploy/tests -p test_readiness.py -v
test_api_prefix_without_local_env (test_readiness.ConsoleDefaults.test_api_prefix_without_local_env) ... FAIL
test_html_and_mismatched_status_are_retried (test_readiness.StartupTests.test_html_and_mismatched_status_are_retried) ... FAIL
test_html_is_not_ready (test_readiness.StartupTests.test_html_is_not_ready) ... FAIL
test_initial_setup_is_reachable (test_readiness.StartupTests.test_initial_setup_is_reachable) ... FAIL
test_invalid_core_never_starts_console (test_readiness.StartupTests.test_invalid_core_never_starts_console) ... FAIL
test_stalled_proxy_has_deadline (test_readiness.StartupTests.test_stalled_proxy_has_deadline) ... FAIL
test_up_starts_console_only_after_core (test_readiness.StartupTests.test_up_starts_console_only_after_core) ... FAIL
AssertionError: None != '/api'
AssertionError: 2 != 4
AssertionError: Lists differ: [] != ['core', 'core', 'console']
Ran 7 tests in 9.927s
FAILED (failures=7)
```

## green

本轮实测，最终覆盖数以 deploy-final 为准。

13:51:59 开始，耗时 19.473 秒，退出码 0。

```text
python -B -m unittest discover -s deploy/tests -p test_readiness.py -v
test_api_prefix_without_local_env (test_readiness.ConsoleDefaults.test_api_prefix_without_local_env) ... ok
test_html_and_mismatched_status_are_retried (test_readiness.StartupTests.test_html_and_mismatched_status_are_retried) ... ok
test_html_is_not_ready (test_readiness.StartupTests.test_html_is_not_ready) ... ok
test_initial_setup_is_reachable (test_readiness.StartupTests.test_initial_setup_is_reachable) ... ok
test_invalid_core_never_starts_console (test_readiness.StartupTests.test_invalid_core_never_starts_console) ... ok
test_stalled_proxy_has_deadline (test_readiness.StartupTests.test_stalled_proxy_has_deadline) ... ok
test_up_starts_console_only_after_core (test_readiness.StartupTests.test_up_starts_console_only_after_core) ... ok

----------------------------------------------------------------------
Ran 7 tests in 18.781s

OK
```

## strict-red

追加字段大小写测试，发现错误键名被接受，预期 4 次请求但只观察到 3 次。

13:57:00 开始，耗时 2.848 秒，退出码 1。

```text
python -B -m unittest discover -s deploy/tests -p test_readiness.py -k exact_json -v
test_requires_exact_json_status_key (test_readiness.StartupTests.test_requires_exact_json_status_key) ... FAIL
AssertionError: 3 != 4
console pending (attempt=1 elapsed_ms=25 reason=ArgumentException)
console => READY (attempt=2 elapsed_ms=1030)
Ran 1 test in 2.124s
FAILED (failures=1)
```

## deploy-final

独立采集，保留测试方法与计数。

13:57:20 开始，耗时 32.971 秒，退出码 0。

```text
python -B -m unittest discover -s deploy/tests -v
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
test_api_prefix_without_local_env (test_readiness.ConsoleDefaults.test_api_prefix_without_local_env) ... ok
test_html_and_mismatched_status_are_retried (test_readiness.StartupTests.test_html_and_mismatched_status_are_retried) ... ok
test_html_is_not_ready (test_readiness.StartupTests.test_html_is_not_ready) ... ok
test_initial_setup_is_reachable (test_readiness.StartupTests.test_initial_setup_is_reachable) ... ok
test_invalid_core_never_starts_console (test_readiness.StartupTests.test_invalid_core_never_starts_console) ... ok
test_requires_exact_json_status_key (test_readiness.StartupTests.test_requires_exact_json_status_key) ... ok
test_stalled_proxy_has_deadline (test_readiness.StartupTests.test_stalled_proxy_has_deadline) ... ok
test_up_starts_console_only_after_core (test_readiness.StartupTests.test_up_starts_console_only_after_core) ... ok
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok
test_accepts_reference_values_by_id (test_simulation.SimulationResultTests.test_accepts_reference_values_by_id) ... ok
test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) ... ok
test_g0_requires_only_id_and_measurement_in_each_row (test_simulation.SimulationResultTests.test_g0_requires_only_id_and_measurement_in_each_row) ... ok
test_rejects_duplicate_bus_and_out_of_tolerance_values (test_simulation.SimulationResultTests.test_rejects_duplicate_bus_and_out_of_tolerance_values) ... ok
test_rejects_incorrect_loading_units (test_simulation.SimulationResultTests.test_rejects_incorrect_loading_units) ... ok
test_rejects_wrong_case_and_unconverged_result (test_simulation.SimulationResultTests.test_rejects_wrong_case_and_unconverged_result) ... ok

----------------------------------------------------------------------
Ran 25 tests in 32.270s

OK
```

## browser

同一组主分支前端模块分别读取旧、新 Compose 配置。

13:55:10 开始，耗时 8.713 秒，退出码 0。

```text
node <临时目录>/route.mjs <仓库根目录>
Chrome 159.0.8154.59 Vite 8.2.2 clean checkout modules + loopback setup service
{"prefix":"missing","state":"READY","seen":[["/noauth/setup/state",200,"text/html"]],"hits":0,"dest":"/auth/setup"}
{"prefix":"/api","state":"READY","seen":[["/api/noauth/setup/state",200,"application/json"]],"hits":1,"dest":"/auth/login"}
{"prefix":"/api","state":"ACCOUNT_REQUIRED","seen":[["/api/noauth/setup/state",200,"application/json"]],"hits":1,"dest":"/auth/setup"}
```

## comparison-final

按统一的模拟延迟执行旧版与修复版启动流程。

13:57:55 开始，耗时 23.501 秒，退出码 0。

```text
python -B <临时目录>/compare.py
simultaneous first_READY_ms {'console': 1618, 'core': 1743} console_start_ms 14 pre_ready_samples {'core': 15, 'console': 14}

ordered first_READY_ms {'core': 1655, 'console': 2166} console_start_ms 2163 pre_ready_samples {'core': 15, 'console': 0}
core pending (attempt=1 elapsed_ms=54 reason=HTTP 503)
core pending (attempt=2 elapsed_ms=1082 reason=HTTP 503)
core => READY (attempt=3 elapsed_ms=2107)
console => READY (attempt=1 elapsed_ms=4)
```

## capture

独立采集，保留测试方法与计数。

13:58:19 开始，耗时 1.481 秒，退出码 0。

```text
python -B -m unittest discover -s records/tests -v
test_existing_run_cannot_be_overwritten (test_capture.CaptureTests.test_existing_run_cannot_be_overwritten) ... ok
test_launch_error_records_reason (test_capture.CaptureTests.test_launch_error_records_reason) ... ok
test_nonzero_exit_retains_both_streams (test_capture.CaptureTests.test_nonzero_exit_retains_both_streams) ... ok
test_timeout_preserves_partial_output (test_capture.CaptureTests.test_timeout_preserves_partial_output) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.716s

OK
```

## manifests

依次用 git show 读取下列版本中的文件并重算 SHA-256。先前试查时 #27 的 README.md 误取仓库根目录同名文件，以下已改为按对应清单目录解析。

13:56:29 开始，耗时 3.06 秒，退出码 0。

```text
python -B <本地核对脚本>/confirmed.py
HEAD c049f1fa7b187125f7f9f1f9151f46c0272ac376
team/pr/16-dec18 d92c2794747661bb9f92185bb5b140fb39cf4597
team/pr/18 050fc3261a6e7a5161c7cb4f87ddfb1d95898847
team/pr/27 8f13a3b00702da3e3259c0fd108c942911d6f0f6
team/pr/33 b7d327a5e92367fea3bc26cc3f285df9238d2c7a
Dockerfile identical to main: True
requirements.txt identical to main: True
tests/http/test_service.py identical to main: True
tests/case/test_case.py identical to main: True
records/sprint-1/T1-a/20261214-local/SHA256SUMS.txt matched 64 total 73 missing 1 mismatched 8
missing: ['agent-team/start.sh'] mismatched: ['agent-team/README.md', 'records/sprint-1/T1-a/20261214-local/report.md', 'records/sprint-1/T1-a/README.md', 'tests/baseline/README.md', 'tests/baseline/run_offline.py', 'tests/e2e/README.md', 'tests/e2e/cases.json', 'tests/e2e/cases.md']
records/sprint-2/B2/20261218-review-fixes/SHA256SUMS.txt matched 31 total 32 missing 1 mismatched 0
missing: ['dsh/tester/test-output.log'] mismatched: []
```
