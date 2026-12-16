# 候选版本复核记录

2026-12-16，北京时间。下列命令省略本机绝对路径，按相对路径标明执行位置。输出节选自 `records/capture.py` 的 stdout、stderr 和 command.json。原始输出留在本机。

## inventory-r2

从各分支读取对应文件的 Git 对象并比较临时目录中的原始字节。对每份清单按其记录目录、运行目录或仓库根目录解析路径，逐项重算 SHA-256。#16 未匹配的记录单独列出，采集命令正常完成不代表所有清单均匹配。

10:59:30，耗时 2.125 秒，退出码 0

```text
git merge-tree --write-tree team/pr/10 team/pr/21
python -B verify-r2.py <候选目录>  # 本机核对程序

team/main 7f7aeaa8d511acfe3ab29e8a9af65a2a71328405
team/pr/10 4d69ddce0d199db81c14ab5395fb582c4485ed60
team/pr/21 fc26ec5d151eb389521950858e72d810f9632d27
team/pr/16 f187f360ba9e74e6d6503a1779887777c29cd674
verified staged Git blobs: 3401
PR 10 + PR 21 temporary tree: 1dc8b57bec93aa43c2f3cf88730606353b072e66
combined enums/authority.ts equals PR 21
combined store/auth.ts equals PR 21
records/sprint-1/U1-b/20261215-g0/evidence/SHA256SUMS.txt 12 matched of 12 missing= 0 mismatch= 0
records/sprint-1/U1-b/20261216-submit/evidence/SHA256SUMS.txt 9 matched of 9 missing= 0 mismatch= 0
records/sprint-1/B1/20261214-completion/SHA256SUMS.txt 38 matched of 38 missing= 0 mismatch= 0
records/sprint-1/B1/20261215-dsh/SHA256SUMS.txt 17 matched of 17 missing= 0 mismatch= 0
records/sprint-1/B1/20261215-pr-followup/SHA256SUMS.txt 47 matched of 47 missing= 0 mismatch= 0
records/sprint-1/B1/20261216-review-r2/SHA256SUMS.txt 29 matched of 29 missing= 0 mismatch= 0
records/sprint-1/T1-a/20261214-local/SHA256SUMS.txt 66 matched of 73 missing= 1 mismatch= 6
unresolved ['agent-team/start.sh'] different ['agent-team/README.md', 'tests/baseline/README.md', 'tests/baseline/run_offline.py', 'tests/e2e/README.md', 'tests/e2e/cases.json', 'tests/e2e/cases.md']
records/sprint-1/E1-c/20261214-compose/evidence/SHA256SUMS.txt 5 matched of 5 missing= 0 mismatch= 0
records/sprint-1/E1-c/20261214-kafka/evidence/SHA256SUMS.txt 2 matched of 2 missing= 0 mismatch= 0
records/sprint-1/E1-c/20261215-g0/evidence/SHA256SUMS.txt 2 matched of 2 missing= 0 mismatch= 0
records/sprint-1/E1-c/20261215-main/evidence/SHA256SUMS.txt 3 matched of 3 missing= 0 mismatch= 0
records/sprint-1/E1-c/20261215-storage/evidence/SHA256SUMS.txt 2 matched of 2 missing= 0 mismatch= 0
```

## api-r2

以主分支检查脚本读取 #10 Java 主源码和 #21 控制台源码。

10:59:33，耗时 1.666 秒，退出码 0

```text
python -B -m unittest discover -s <候选目录>/app/script/test -p test_api_contract.py -v

test_every_call_is_served_with_its_verb (test_api_contract.ConsoleCallContract.test_every_call_is_served_with_its_verb) ... ok
test_the_allowlist_is_empty (test_api_contract.ConsoleCallContract.test_the_allowlist_is_empty) ... ok
test_the_console_makes_calls (test_api_contract.ConsoleCallContract.test_the_console_makes_calls) ... ok
test_every_generated_path_is_served (test_api_contract.GeneratedClientContract.test_every_generated_path_is_served) ... ok
test_every_served_route_is_documented_or_recorded (test_api_contract.GeneratedClientContract.test_every_served_route_is_documented_or_recorded) ... ok
test_the_generated_client_declares_operations (test_api_contract.GeneratedClientContract.test_the_generated_client_declares_operations) ... ok
test_the_generated_exceptions_are_still_needed (test_api_contract.GeneratedClientContract.test_the_generated_exceptions_are_still_needed) ... ok
test_the_undocumented_list_has_no_stale_entries (test_api_contract.GeneratedClientContract.test_the_undocumented_list_has_no_stale_entries) ... ok
test_every_module_that_calls_the_api_imports_a_helper (test_api_contract.ModuleContract.test_every_module_that_calls_the_api_imports_a_helper) ... ok
test_no_module_calls_request_client_directly (test_api_contract.ModuleContract.test_no_module_calls_request_client_directly) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.984s

OK
```

## ui-r2

同一候选目录下检查页面、路由与翻译键。

10:59:35，耗时 0.986 秒，退出码 0

```text
python -B -m unittest discover -s <候选目录>/app/script/test -p test_ui_contract.py -v

test_every_template_handler_is_defined (test_ui_contract.HandlerWiringTest.test_every_template_handler_is_defined) ... ok
test_api_imports_resolve (test_ui_contract.ImportWiringTest.test_api_imports_resolve) ... ok
test_the_report_page_uses_the_scheduler_api (test_ui_contract.ImportWiringTest.test_the_report_page_uses_the_scheduler_api) ... ok
test_every_route_module_points_at_files_that_exist (test_ui_contract.RouterWiringTest.test_every_route_module_points_at_files_that_exist) ... ok
test_the_report_page_is_routed (test_ui_contract.RouterWiringTest.test_the_report_page_is_routed) ... ok
test_translations_exist_for_every_key_the_console_uses (test_ui_contract.TranslationWiringTest.test_translations_exist_for_every_key_the_console_uses) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.240s

OK
```

## request-r2

使用 #21 自带的请求适配测试。

10:59:37，耗时 0.151 秒，退出码 0

```text
node --test <候选目录>/app/deliverable/webconsole/src/apps/console/tests/simulation-request.test.mjs

✔ posts the fixed case through the authenticated core client (2.1794ms)
✔ rejects invalid success bodies without displaying a partial result (1.5483ms)
✔ maps each core rejection to a page status without returning response text (0.7075ms)
✔ enforces the page deadline even when the shared client is waiting (0.6514ms)
✔ cancels a pending transport when its page is disposed (0.2252ms)
ℹ tests 5
ℹ suites 0
ℹ pass 5
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 109.495
```

## preview-repeat

在 #21 的 `records/sprint-1/U1-a/preview` 中按锁文件安装依赖，使用上游 stage.mjs 和测试文件。临时配置只指定现有 Chrome、使用本地 Vite 启动相同预览及独立结果目录。基址为 127.0.0.1 的 4181 端口。输出依次包含 Chrome、Node.js、Playwright 版本。构建给出大于 500 kB 的包体积提示。

10:58:56，耗时 15.809 秒，退出码 0

```text
node stage.mjs
node node_modules/vue-tsc/bin/vue-tsc.js --noEmit -p tsconfig.json
node node_modules/vite/bin/vite.js build
node node_modules/@playwright/test/cli.js test --config member5-preview.config.mjs --workers 1 --reporter=list

Chrome 159.0.8154.59
v24.15.0
1.66.0
vue-tsc passed
vite v8.2.2 building client environment for production...
transforming...
✓ 3758 modules transformed.
rendering chunks...
computing gzip size...
.preview-work/dist/tests/simulation-preview.html             0.69 kB │ gzip:   0.43 kB
.preview-work/dist/assets/simulation-preview-BQyAjfMP.css    0.18 kB │ gzip:   0.14 kB
.preview-work/dist/assets/simulation-preview-o1SBd3mg.js   918.32 kB │ gzip: 270.09 kB

✓ built in 1.98s

Running 6 tests using 1 worker

  ok 1 .preview-work\tests\simulation.spec.mjs:9:1 › runs the fixed case and prevents repeat submissions while pending (2.2s)
  ok 2 .preview-work\tests\simulation.spec.mjs:39:1 › clears previous results as soon as another calculation starts (2.0s)
  ok 3 .preview-work\tests\simulation.spec.mjs:63:3 › reports forbidden without showing result tables (1.1s)
  ok 4 .preview-work\tests\simulation.spec.mjs:63:3 › reports timeout without showing result tables (1.1s)
  ok 5 .preview-work\tests\simulation.spec.mjs:63:3 › reports nonconverged without showing result tables (1.1s)
  ok 6 .preview-work\tests\simulation.spec.mjs:74:1 › supports keyboard operation and keeps both tables in a narrow viewport (1.1s)

  6 passed (10.5s)
```

## focused

按 [#10 的定向脚本](https://github.com/ruochen30-wq/SE-Testing-Lab/blob/4d69ddce0d199db81c14ab5395fb582c4485ed60/records/sprint-1/B1/20261215-pr-followup/run-focused.sh)布置临时 Maven 工程，使用原 POM、两份主源码及两份测试类。Windows 下用 PowerShell 复制，Maven 3.9.15、JDK 26、目标版本 17。以下四个文件名后是本地 SHA-256。

10:59:56，耗时 86.742 秒，退出码 0

```text
mvn -B -ntp -Dtest=SimulationControllerTest,SimulationClientTest test

SimulationClient.java E6B3D92291F9127320F3998DFE98606DCF0B60EF86360C6F753C44819AAB8909
SimulationController.java BB01BED5412BA306113A1503BACCB13B5B7508BA02ED5BD89CD61FD458F87F14
SimulationClientTest.java A6983A93264334CEB47308FBAB141FD1A60BB58AAD5EC15111144CF946565A5F
SimulationControllerTest.java 827E3062266052C579B19C2D1A1D3CA816A57632E6375554BEE0A0837D56DD95
[INFO] Compiling 2 source files with javac [debug release 17] to target\classes
[INFO] Compiling 2 source files with javac [debug release 17] to target\test-classes
[INFO] Running com.sconnect.server.controller.SimulationControllerTest
PASS total response timeout returned in 102 ms
[INFO] Tests run: 9, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.821 s -- in com.sconnect.server.controller.SimulationControllerTest
[INFO] Running com.sconnect.server.service.simulation.SimulationClientTest
PASS total response timeout returned in 101 ms
[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.239 s -- in com.sconnect.server.service.simulation.SimulationClientTest
[INFO] Tests run: 12, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
```

## deadline-build-repeat

直接使用 #10 新版客户端和下方临时测试程序，未修改客户端。

11:00:54，耗时 1.218 秒，退出码 0

```text
javac -J-Xmx160m -d . SimulationClient.java DeadlineCheck.java
```

## deadline

独立验证 5 秒等待时限。测试服务只返回空 JSON 对象，仅核对客户端传输行为。首次响应正常，第二次发送首字节后延迟正文。

11:00:56，耗时 8.9 秒，退出码 0

```text
java -Xmx96m -cp . DeadlineCheck

warmup=200 first_byte_flushed_ms=2 body_delay_ms=7500 timeout_ms=5000 observed_ms=5001 exception=HttpTimeoutException calls=2
```

<details>
<summary>本机复现实验使用的 DeadlineCheck.java</summary>

```java
import com.sconnect.server.service.simulation.SimulationClient;
import com.sun.net.httpserver.HttpServer;
import java.net.*;
import java.net.http.HttpTimeoutException;
import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicLong;

public class DeadlineCheck {
    public static void main(String[] args) throws Exception {
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        var calls = new AtomicInteger();
        var flushed = new AtomicLong();
        server.createContext("/simulate", e -> {
            try (e) {
                e.getRequestBody().readAllBytes();
                int n = calls.incrementAndGet();
                e.sendResponseHeaders(200, 2);
                var out = e.getResponseBody();
                out.write('{');
                out.flush();
                if (n == 2) {
                    flushed.set(System.nanoTime());
                    try { Thread.sleep(7500); }
                    catch (InterruptedException ex) { Thread.currentThread().interrupt(); return; }
                }
                out.write('}');
            }
        });
        server.start();
        try {
            var uri = URI.create("http://127.0.0.1:" + server.getAddress().getPort() + "/simulate");
            var client = new SimulationClient(uri, Duration.ofSeconds(2), Duration.ofSeconds(5));
            String input = "{\"caseId\":\"two-bus-20kv-v1\"}";
            var warm = client.run(input);
            if (warm.statusCode() != 200 || !warm.body().equals("{}")) throw new AssertionError();
            long start = System.nanoTime();
            try { client.run(input); throw new AssertionError("slow body returned as success"); }
            catch (HttpTimeoutException expected) {
                long ms = (System.nanoTime() - start) / 1_000_000;
                long first = (flushed.get() - start) / 1_000_000;
                System.out.printf("warmup=200 first_byte_flushed_ms=%d body_delay_ms=7500 timeout_ms=5000 observed_ms=%d exception=%s calls=%d%n",
                        first, ms, expected.getClass().getSimpleName(), calls.get());
                if (first < 0 || first > 1000 || ms < 4800 || ms >= 7000 || calls.get() != 2) throw new AssertionError();
            }
        } finally { server.stop(0); }
    }
}
```

</details>

## deploy-repeat

主分支部署回归。涉及保护逻辑的用例使用模拟命令。

10:56:33，耗时 10.636 秒，退出码 0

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
test_simulation_shares_core_network_without_publishing_ports (test_simulation.SimulationDeploymentTests.test_simulation_shares_core_network_without_publishing_ports) ... ok
test_accepts_reference_values_by_id (test_simulation.SimulationResultTests.test_accepts_reference_values_by_id) ... ok
test_g0_rejects_extra_response_fields (test_simulation.SimulationResultTests.test_g0_rejects_extra_response_fields) ... ok
test_g0_requires_only_id_and_measurement_in_each_row (test_simulation.SimulationResultTests.test_g0_requires_only_id_and_measurement_in_each_row) ... ok
test_rejects_duplicate_bus_and_out_of_tolerance_values (test_simulation.SimulationResultTests.test_rejects_duplicate_bus_and_out_of_tolerance_values) ... ok
test_rejects_incorrect_loading_units (test_simulation.SimulationResultTests.test_rejects_incorrect_loading_units) ... ok
test_rejects_wrong_case_and_unconverged_result (test_simulation.SimulationResultTests.test_rejects_wrong_case_and_unconverged_result) ... ok

----------------------------------------------------------------------
Ran 17 tests in 10.009s

OK
```

## capture

主分支命令采集测试。

10:56:14，耗时 2.963 秒，退出码 0

```text
python -B -m unittest discover -s records/tests -v

test_existing_run_cannot_be_overwritten (test_capture.CaptureTests.test_existing_run_cannot_be_overwritten) ... ok
test_launch_error_records_reason (test_capture.CaptureTests.test_launch_error_records_reason) ... ok
test_nonzero_exit_retains_both_streams (test_capture.CaptureTests.test_nonzero_exit_retains_both_streams) ... ok
test_timeout_preserves_partial_output (test_capture.CaptureTests.test_timeout_preserves_partial_output) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.907s

OK
```

## attempts

首次失败和复跑均保留。三项问题均与验证环境或临时测试程序有关。

- 10:52:55，耗时 198.658 秒，退出码 1。运行部署回归时 `docker compose config` 超过用例的 30 秒时限。Docker Desktop 退出后原样复跑，未放宽超时。

- 10:55:44，耗时 26.689 秒，退出码 1。预览首次通过类型检查后缺少 Windows 原生包。按锁文件的版本和完整性校验信息补装 `@rolldown/binding-win32-x64-msvc` 1.2.19、`lightningcss-win32-x64-msvc` 1.33.0，再运行相同测试。

- 11:00:17，耗时 1.239 秒，退出码 1。首版临时测试程序误用 `status()`，按响应类改为 `statusCode()` 后重新编译。
