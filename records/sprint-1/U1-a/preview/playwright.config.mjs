import { defineConfig } from '@playwright/test';

const baseURL = 'http://127.0.0.1:4181';
// 固定独立预览基址，覆盖外壳继承的 PLAYWRIGHT_BASE_URL，避免共享测试的 test.use 将请求导向其他站点。
process.env.PLAYWRIGHT_BASE_URL = baseURL;

export default defineConfig({
  testDir: './.preview-work/tests',
  testMatch: 'simulation.spec.mjs',
  workers: 1,
  use: { baseURL, browserName: 'chromium' },
  webServer: {
    // 启动 Vite preview 静态提供 vite build 产物；--outDir 相对 vite.config.mjs 的 root（.preview-work），即 .preview-work/dist。
    command:
      'npm exec --offline -- vite preview --host 127.0.0.1 --port 4181 --strictPort --outDir dist',
    url: baseURL + '/tests/simulation-preview.html',
    // 4181 已有服务（如手动 npm run dev）时直接报错，避免静默复用；端口占用由 strictPort 兜底。
    reuseExistingServer: false,
  },
});
