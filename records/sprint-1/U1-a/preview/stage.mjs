import { copyFile, mkdir } from 'node:fs/promises';

const consoleRoot = new URL(
  '../../../../app/deliverable/webconsole/src/apps/console/',
  import.meta.url,
);
const previewRoot = new URL('./.preview-work/', import.meta.url);
const files = [
  'src/views/console/simulation/fixed-case.vue',
  'tests/simulation-preview.html',
  'tests/simulation.spec.mjs',
];

await Promise.all(
  files.map(async (file) => {
    const target = new URL(file, previewRoot);
    await mkdir(new URL('.', target), { recursive: true });
    await copyFile(new URL(file, consoleRoot), target);
  }),
);
