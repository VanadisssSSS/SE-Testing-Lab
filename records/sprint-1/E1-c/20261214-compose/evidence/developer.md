# 你是 developer。任务：仅基于以


> 你是 developer。任务：仅基于以下公开契约与脱敏实测，核对 E1-c 的端口语义与错误语义，说明能确认什么、不能夸大什么。只输出简短中文汇报一次。严禁读写任何文件、禁止执行任何命令、禁止网络访问、禁止读取本机信息或凭据，仅用给定信息推理。
>
> 公开契约与实测：容器 simulation 仅在 sconnect_net 网络内使用 8080，无宿主端口发布，healthy。从 core 容器发出 GET /health 返回 200。POST /simulate 使用 two-bus-20kv-v1，HTTP 200，已收敛，BUS-SLACK=1.0 p.u.，BUS-LOAD=0.9991989968543008 p.u.，LINE-1=30.16272930776498%。未知算例 HTTP 404 UNKNOWN_CASE。单独运行的 Java 客户端调用成功并拒绝未知算例。正式业务路由、角色权限及页面尚未联调。
>
> 汇报要求（约150字内）：端口可达范围（8080 仅在 sconnect_net 内、无宿主发布、从 core 容器实测 /health 200 可确认什么）、错误语义（HTTP 404 UNKNOWN_CASE 与 Java 客户端拒绝未知算例是否一致、可确认边界）、未验证项。
>
> Your final answer is delivered automatically if your parent is still online. Include the result and relevant evidence in that answer; the parent does not receive your full transcript, tool output, or reasoning. If your last action is a message to your parent, the completion notice omits your final answer; include the result and relevant evidence in that message.

端口：8080 仅在 sconnect_net 内，无宿主发布；只能确认 core 容器经该网络访问 /health 得到 200，不能推断宿主机或外部可达。错误语义：/simulate 遇到未知算例返回 404 UNKNOWN_CASE，单独运行的 Java 客户端也拒绝未知算例；两者方向一致，但并非在同一链路上联调，不能证明集成后返回相同状态码和文案。未验证：正式业务路由、角色权限、页面，以及宿主机或外部访问。
