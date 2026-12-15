# E2 候选环境检查 · 负载倍率

2026-12-15，同学 5，Sprint 2 预验证。来源为 [#18](https://github.com/k0mondor/SE-Testing-Lab/pull/18) 的 `2ead691e0a9e18a2c215d24e988705a7a79230af`，关联 [#17](https://github.com/k0mondor/SE-Testing-Lab/issues/17)。采集工作区 `6571b22` 含部署与归档改动。未替换正在运行的固定算例服务。

[作者记录](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/README.md)提供开发过程和四角色导出。5 号本次只复跑命令，未另开模型会话。核对候选 Dockerfile 和 requirements.txt 与 #12 的 `185b0fc` 相同，使用[已构建的镜像](../../../sprint-1/E1-c/20261215-g0/report.md)。将候选提交的 case.py、service.py、reference.py 和三个测试文件按仓库原有 app 目录层级导出到空目录 `<suite>`，只读挂载，禁用网络，限制 2 CPU 和 700 MiB。

预期原有算例 2 项、HTTP 10 项和新倍率 4 项均通过。实测 16/16 通过，包含默认值、上下界、非法输入、重复及并发隔离。使用模块测试客户端，无真实 core 账号或页面，未测吞吐、历史、故障恢复或高可用。#10 的 `2f7cdfe` 仍只允许 caseId。

## 命令和输出

`records/capture.py` 记录于 UTC 2026-12-15T14:34:55.924351+00:00，耗时 8.828 秒，退出码 0。原始文件保存在 `raw/factor/`。本地挂载路径换为 `<suite>`，stdout 为空。

```json
["docker", "run", "--rm", "--network", "none", "--read-only", "--tmpfs", "/tmp:rw,size=64m", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--pull", "never", "--cpus", "2", "--memory", "700m", "--workdir", "/suite", "--mount", "type=bind,src=<suite>,dst=/suite,readonly", "--entrypoint", "python", "se-testing-lab/simulation:g0-185b0fc", "-B", "-m", "unittest", "-v", "app.deliverable.productservices.simulation.tests.case.test_case", "app.deliverable.productservices.simulation.tests.http.test_service", "app.deliverable.productservices.simulation.tests.factor.test_factor"]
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
test_boundaries_and_repeated_requests (app.deliverable.productservices.simulation.tests.factor.test_factor.FactorTests.test_boundaries_and_repeated_requests) ... ok
test_concurrent_requests (app.deliverable.productservices.simulation.tests.factor.test_factor.FactorTests.test_concurrent_requests) ... ok
test_default_is_one (app.deliverable.productservices.simulation.tests.factor.test_factor.FactorTests.test_default_is_one) ... ok
test_invalid_factors (app.deliverable.productservices.simulation.tests.factor.test_factor.FactorTests.test_invalid_factors) ... ok

----------------------------------------------------------------------
Ran 16 tests in 3.321s

OK
```
