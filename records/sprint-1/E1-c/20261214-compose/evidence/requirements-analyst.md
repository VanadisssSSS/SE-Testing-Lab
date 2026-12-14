# 你是 requirements-analyst。任务：


> 你是 requirements-analyst。任务：基于以下公开契约与脱敏实测，明确 E1-c 内部仿真部署的联调验收范围，并指出已覆盖/未覆盖范围。只输出简短中文汇报一次。严禁读写任何文件、禁止执行任何命令、禁止网络访问、禁止读取本机信息或凭据，仅用给定信息推理。
>
> 公开契约与实测：容器 simulation 仅在 sconnect_net 网络内使用 8080，无宿主端口发布，healthy。从 core 容器发出 GET /health 返回 200。POST /simulate 使用 two-bus-20kv-v1，HTTP 200，已收敛，BUS-SLACK=1.0 p.u.，BUS-LOAD=0.9991989968543008 p.u.，LINE-1=30.16272930776498%。未知算例 HTTP 404 UNKNOWN_CASE。单独运行的 Java 客户端调用成功并拒绝未知算例。正式业务路由、角色权限及页面尚未联调。
>
> 汇报要求（约150字内）：验收范围应包含什么、明确不包含什么、边界与限制。
>
> Your final answer is delivered automatically if your parent is still online. Include the result and relevant evidence in that answer; the parent does not receive your full transcript, tool output, or reasoning. If your last action is a message to your parent, the completion notice omits your final answer; include the result and relevant evidence in that message.

验收范围：simulation 容器 sconnect_net 内 8080 健康检查；two-bus-20kv-v1 仿真返回 200、收敛及母线/线路数值；未知算例 404；Java 客户端调用。不包含：正式业务路由、角色权限、页面联调、宿主端口发布、鉴权及性能。边界：仅内网直连 core 容器，仅单算例实测数值，持久化、并发与安全未验证。
