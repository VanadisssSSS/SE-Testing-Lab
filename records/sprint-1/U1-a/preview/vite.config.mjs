import { fileURLToPath } from 'node:url';

import vue from '@vitejs/plugin-vue';
import { defineConfig } from 'vite';

const root = new URL('./.preview-work/', import.meta.url);

export default defineConfig({
  root: fileURLToPath(root),
  plugins: [vue()],
  server: {
    host: '127.0.0.1',
    port: 4181,
    strictPort: true,
  },
  build: {
    target: 'es2020',
    rolldownOptions: {
      input: fileURLToPath(new URL('tests/simulation-preview.html', root)),
    },
  },
});
