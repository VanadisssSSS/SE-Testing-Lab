<script setup lang="ts">
import { ref } from 'vue';

import { Alert, Button, Card, Table } from 'antdv-next';

type RunError = 'failed' | 'forbidden' | 'timeout';

type SimulationResult = {
  buses: { id: string; voltagePu: number }[];
  converged: boolean;
  lines: { id: string; loadingPercent: number }[];
};

const props = defineProps<{
  caseName: string;
  runCase: () => Promise<SimulationResult | { error: RunError }>;
}>();

const busColumns = [
  { dataIndex: 'id', title: '节点' },
  { dataIndex: 'voltagePu', title: '电压（p.u.）' },
];
const lineColumns = [
  { dataIndex: 'id', title: '线路' },
  { dataIndex: 'loadingPercent', title: '负载率（%）' },
];
const errorMessages: Record<RunError, string> = {
  failed: '仿真运行失败，请重试。',
  forbidden: '当前账号没有运行仿真的权限。',
  timeout: '仿真请求超时，请重试。',
};

const running = ref(false);
const result = ref<SimulationResult>();
const error = ref<RunError>();

async function handleRun() {
  if (running.value) return;

  running.value = true;
  result.value = undefined;
  error.value = undefined;

  try {
    const response = await props.runCase();
    if ('error' in response) {
      error.value = response.error;
    } else {
      result.value = response;
    }
  } catch {
    error.value = 'failed';
  } finally {
    running.value = false;
  }
}
</script>

<template>
  <Card title="固定电网算例">
    <div class="fixed-case">
      <div>
        <p>{{ caseName }}</p>
        <Button
          type="primary"
          :disabled="running"
          :loading="running"
          @click="handleRun"
        >
          运行仿真
        </Button>
      </div>

      <div aria-live="polite">
        <Alert v-if="running" message="正在运行仿真" type="info" show-icon />
        <Alert
          v-else-if="error"
          :message="errorMessages[error]"
          type="error"
          show-icon
        />
        <Alert
          v-else-if="result"
          :message="result.converged ? '仿真已收敛。' : '仿真未收敛。'"
          :type="result.converged ? 'success' : 'warning'"
          show-icon
        />
      </div>

      <template v-if="result?.converged">
        <section aria-labelledby="simulation-node-voltages">
          <h2 id="simulation-node-voltages">节点电压</h2>
          <Table
            :columns="busColumns"
            :data-source="result.buses"
            :pagination="false"
            row-key="id"
            size="small"
          />
        </section>
        <section aria-labelledby="simulation-line-loading">
          <h2 id="simulation-line-loading">线路负载率</h2>
          <Table
            :columns="lineColumns"
            :data-source="result.lines"
            :pagination="false"
            row-key="id"
            size="small"
          />
        </section>
      </template>
    </div>
  </Card>
</template>

<style scoped>
.fixed-case {
  display: grid;
  gap: 16px;
}

.fixed-case h2 {
  margin: 0 0 8px;
  font-size: 16px;
  font-weight: 600;
}
</style>
