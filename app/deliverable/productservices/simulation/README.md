# Sprint 1 固定电网潮流仿真

S1-a 提供独立可执行的两节点电网算例、解析参考和数值验证。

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

参考在 CPython 3.13.2（Windows x64）生成，容差在测试前选定，供成员 4 和组长核准。该算例检验固定输入下的量纲、数值、有限性、对象标识和重复性。pandapower 3.5.6 使用 BSD-3-Clause 许可证，网络建模和结果字段以其对应版本说明为依据。[pandapower 发布页](https://pypi.org/project/pandapower/3.5.6/) · [线路结果单位](https://pandapower.readthedocs.io/en/v3.5.6/elements/line.html)
