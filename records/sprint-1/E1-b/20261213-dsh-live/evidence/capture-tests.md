# E1-b 采集单测记录

同学 5 在仓库根目录执行，基础提交 `6571b22df72030b6defaa6fe4d2ed2ed72510346`，工作区含未提交改动。时间为 UTC。命令按原参数顺序展示，本机仓库路径和 Python 路径分别替换为 `<repo>` 和 `<python>`。移除终端颜色及行尾空白，统一为 UTF-8 和 LF。

## 执行顺序

| 命令记录 | 开始时间 | 耗时（秒） | 限时（秒） | 退出码 |
|---|---|---:|---:|---:|
| [pr-capture-unit](#pr-capture-unit) | 2026-12-13T15:29:30.758204+00:00 | 2.187 | 60 | 0 |

## pr-capture-unit

```text
<python> -B -m unittest discover -s records/tests -v
```

stdout 为空。

stderr

```text
test_existing_run_cannot_be_overwritten (test_capture.CaptureTests.test_existing_run_cannot_be_overwritten) ... ok
test_launch_error_records_reason (test_capture.CaptureTests.test_launch_error_records_reason) ... ok
test_nonzero_exit_retains_both_streams (test_capture.CaptureTests.test_nonzero_exit_retains_both_streams) ... ok
test_timeout_preserves_partial_output (test_capture.CaptureTests.test_timeout_preserves_partial_output) ... ok

----------------------------------------------------------------------
Ran 4 tests in 1.011s

OK
```
