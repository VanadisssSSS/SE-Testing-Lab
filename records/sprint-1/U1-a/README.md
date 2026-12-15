# Sprint 1 固定算例页面原型

任务 U1-a。页面用模拟响应验证运行流程、结果表和异常提示。算例名称和表格数值均为测试数据，真实接口接入与权限入口由 U1-b 验证。

## 复跑页面测试

使用 Node 24.12.0 和 npm。在仓库根目录执行以下命令，不需要启动 SConnect core 或仿真服务。

```sh
cd records/sprint-1/U1-a/preview
npm ci
npm exec -- playwright install chromium
npm run verify
```

[依赖锁文件](preview/package-lock.json)固定独立预览依赖。[预览准备脚本](preview/stage.mjs)把仓库里的 Vue 组件、模拟页面和浏览器测试复制到本地工作目录。[TypeScript 配置](preview/tsconfig.json)用于严格类型检查，[Vite 配置](preview/vite.config.mjs)用于构建和手工开发服务，[Playwright 配置](preview/playwright.config.mjs)负责启动 Vite preview、执行测试并关闭服务。`npm run verify` 依次执行 stage、类型检查、构建和页面测试：先由 `vite build` 生成 `.preview-work/dist`，再由 Playwright 在 `127.0.0.1:4181` 启动 Vite preview 提供该构建产物并验证（测试基址固定为 `http://127.0.0.1:4181`，忽略外壳继承的 `PLAYWRIGHT_BASE_URL`），不启动 Vite 开发服务器，也不会复用 4181 上已有或手动启动的服务（端口被占用时验证直接失败）。验证通过时终端显示构建成功及 `6 passed`。

要手动体验页面，在同一目录运行：

```sh
npm run dev
```

浏览器打开 `http://127.0.0.1:4181/tests/simulation-preview.html`，按 [使用说明](usage-draft.md) 操作。手动 `npm run dev` 仍使用 Vite 开发服务器；运行 `npm run verify` 前先用 Ctrl+C 停止手动预览，释放 4181 端口（验证不会复用手动服务）。

## 已执行的验证

2026 年 12 月 14 日，基于 `6571b22` 创建的本地页面、模拟预览和测试在独立工作区验证。使用 Node 24.12.0、锁定的 Vue 3.5.41、antdv-next 1.5.2、Vite 8.2.2、TypeScript 6.0.3、vue-tsc 3.3.11，以及 Playwright 1.66.0 和本机 Edge。独立 Vite 配置启用 Vue 插件，以测试 HTML 为构建入口。

```sh
node node_modules/vue-tsc/bin/vue-tsc.js --noEmit -p tsconfig.json
node node_modules/vite/bin/vite.js build
PLAYWRIGHT_BASE_URL=http://127.0.0.1:4181 node node_modules/@playwright/test/cli.js test
```

- 组件严格类型检查和独立预览构建均退出 0。构建提示独立预览的 JS 分块超过 500 kB。
- 6 项功能测试通过，覆盖正常运行与防重复提交、开始新运行时清除旧结果及失败后恢复、无权限、超时、不收敛，以及键盘操作和 390 px 窄屏。另检查了 390 px 和 1280 px 两种宽度的运行结果截图。

审查补件使用仓库里的独立配置复跑。DSH 四个预设角色完成需求交接、错误基址复现、配置修复和回归。修复后及独立复核均通过类型检查、构建和 6 项 Chromium 测试。见 [DSH 会话与执行证据](20261214-preview-followup/report.md)。

## U1-b 联调确认项

- 与 2 号及组长确认 core 接口路径、方法、算例标识、请求和响应示例、错误状态、仿真工程师权限及联调环境。
- 与 1 号确认正式算例、单位、显示精度、参考结果和容差，再用测试账号验证菜单入口、拒绝路径和真实运行。
- 真实运行记录包含提交版本、环境、账号角色、输入、预期与实际结果、运行标识和证据位置。完整前端工作区构建与 SConnect 联调在该环境验证。
