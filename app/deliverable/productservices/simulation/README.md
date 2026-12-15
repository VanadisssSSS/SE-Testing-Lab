# Sprint 1 固定电网潮流仿真

S1-a 提供独立算例和解析参考。S1-b 实现供 SConnect core 调用的内部 HTTP 服务。内部接口遵循 [G0 v1](../../../../docs/architecture.md)，runId 由 core 生成。

## 本地运行

在仓库根目录使用 PowerShell。安装 CPython 3.13.2 和 uv，以下命令使用锁定的解释器及依赖。

```powershell
$sim = 'app/deliverable/productservices/simulation'
$env:UV_CACHE_DIR = Join-Path $PWD '.tmp/uv-cache'
uv venv --python 3.13.2 .tmp/simulation-env
uv pip sync --python .tmp/simulation-env/Scripts/python.exe "$sim/requirements.txt"
$python = '.\.tmp\simulation-env\Scripts\python.exe'
$env:OPENBLAS_NUM_THREADS = '1'

& $python -m app.deliverable.productservices.simulation.reference
& $python -m app.deliverable.productservices.simulation.case
& $python -B -m unittest discover -s "$sim/tests/case" -v
& $python -B -m unittest discover -s "$sim/tests/http" -v
& .\.tmp\simulation-env\Scripts\waitress-serve.exe --listen=127.0.0.1:8080 --threads=2 app.deliverable.productservices.simulation.service:app
```

从另一终端调用。

```powershell
Invoke-RestMethod http://127.0.0.1:8080/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8080/simulate -ContentType application/json -Body (@{caseId='two-bus-20kv-v1'} | ConvertTo-Json -Compress) | ConvertTo-Json -Depth 5
```

## 固定算例与数值验收

`two-bus-20kv-v1` 是本项目自定义的平衡三相稳态测试网络，输入和拓扑见 [构造代码](case.py)。

| 对象或输入 | 定义 |
|---|---|
| 系统基准 | 1 MVA，50 Hz，两侧均为 20 kV 线电压 |
| `BUS-SLACK` | 平衡节点，电压 1.0 p.u.，相角 0° |
| `BUS-LOAD` | 恒功率负荷，消耗 1.0 MW 和 0.3 Mvar |
| `LINE-1` | 从平衡节点接至负荷节点，1 km，R 为 0.2 Ω/km，X 为 0.4 Ω/km，并联电纳和电导为零，额定电流 0.1 kA |

[独立参考脚本](reference.py) 使用 Python 标准库 Decimal（40 位精度），不读取 pandapower 或 HTTP 输出。由接收端关系 `S = Vr × conj(I)` 和线路关系 `Vs = Vr + Z × I`，以下相量使用平衡系统的每相等值，标幺基准用三相容量 1 MVA 和线电压 20 kV 表示。以 `u = |Vr|²` 得到 `u² + [2(rp + xq) − |Vs|²]u + (r² + x²)(p² + q²) = 0`。取高电压根，线路负载率由电流幅值除以额定电流计算。

| 对象 | 指标 | 单位 | 解析参考值 | 绝对容差 |
|---|---|---|---:|---:|
| 算例 | 收敛状态 | 布尔值 | true | 精确相等 |
| `BUS-SLACK` | 电压幅值 | p.u. | 1.0 | 1e-8 p.u. |
| `BUS-LOAD` | 电压幅值 | p.u. | 0.9991989968543008 | 1e-8 p.u. |
| `LINE-1` | 线路负载率 | % | 30.162729307766934 | 1e-5 个百分点 |

参考在 CPython 3.13.2（Windows x64）生成，容差在测试前选定，已纳入 [G0 验收基线](../../../../docs/requirements.md)。该算例检验固定输入下的量纲、数值、有限性、对象标识和重复性。pandapower 3.5.6 使用 BSD-3-Clause 许可证，网络建模和结果字段以其对应版本说明为依据。[pandapower 发布页](https://pypi.org/project/pandapower/3.5.6/) · [线路结果单位](https://pandapower.readthedocs.io/en/v3.5.6/elements/line.html)

## G0 v1 内部 HTTP 契约

- `GET /health` 返回 HTTP 200 和 `{"status":"ok"}`，检查 HTTP 服务存活。
- `POST /simulate` 接收 `Content-Type: application/json`，请求体为 `{"caseId":"two-bus-20kv-v1"}`，最大 4096 字节。S1 只接收这一个字段。
- 成功返回 HTTP 200。下例中的数值已经舍入，实际接口保留计算精度。

```json
{
  "caseId": "two-bus-20kv-v1",
  "converged": true,
  "buses": [{"id": "BUS-SLACK", "voltagePu": 1.0}, {"id": "BUS-LOAD", "voltagePu": 0.999198997}],
  "lines": [{"id": "LINE-1", "loadingPercent": 30.1627293}]
}
```

`POST /simulate` 处理该请求时，失败响应为 `{"error":{"code":"INVALID_INPUT","message":"..."}}`。算例标识按原字符串匹配。core 按 HTTP 状态及 `error.code` 映射，消息供诊断。

| HTTP | 错误码 | 触发条件 |
|---|---|---|
| 400 | `INVALID_INPUT` | JSON 语法错误，或字段、类型不符合要求 |
| 404 | `UNKNOWN_CASE` | 标识合法，但算例不在预定义范围 |
| 413 | `PAYLOAD_TOO_LARGE` | JSON 请求体大于 4096 字节 |
| 415 | `UNSUPPORTED_MEDIA_TYPE` | 请求未使用 JSON Content-Type |
| 422 | `NOT_CONVERGED` | 求解器报告未收敛 |
| 500 | `INTERNAL_ERROR` | 服务异常或输出包含非有限值 |

core 配置为 `simulation.endpoint=http://simulation:8080/simulate`、连接超时 2 秒、请求超时 5 秒。超时由 core 客户端处理。成员 3 可按 `voltagePu` 展示 6 位小数、`loadingPercent` 展示 4 位小数，页面通过 core 获取结果。数值验收使用 API 原始数值，界面按显示精度舍入。

## Docker 交接

```powershell
docker build -t se-testing-simulation:sprint1 app/deliverable/productservices/simulation
docker run --rm --publish 127.0.0.1:8080:8080 se-testing-simulation:sprint1
```

镜像以普通用户运行，监听容器端口 8080，内置 `GET /health` 检查，Waitress 使用两个工作线程，OpenBLAS 使用单线程。成员 5 将服务加入内部 Compose 网络并实测资源用量，core 通过内部地址访问。上面的端口映射用于本机复验。
