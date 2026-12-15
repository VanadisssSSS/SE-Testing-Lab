"""Exercise the PowerShell infrastructure entry with a stubbed Compose runner."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


XINFRA = Path(__file__).resolve().parents[2] / "app" / "script" / "xinfra.ps1"
PWSH = shutil.which("pwsh")

STUB = r"""
function Import-Config {}
function Set-Profile { param([string]$Profile) }
function Assert-Docker {}
function Test-InfraRunning { $false }
function Write-Log { param([string]$Message) Write-Output $Message }
function Write-Warn { param([string]$Message) Write-Warning $Message }
function Stop-WithError { param([string]$Message) Write-Error $Message; exit 1 }
function docker {
    $global:LASTEXITCODE = 0
    if ($args[0] -eq 'ps') { 'aaa kafka-1'; 'bbb postgres' }
    if ($args[0] -eq 'diff') {
        if ($args[1] -ne 'aaa') { throw 'Only inspect Kafka containers' }
        if ($env:XINFRA_TEST_FAIL -eq 'diff') { $global:LASTEXITCODE = 1 }
        if ($env:XINFRA_TEST_FAIL -eq 'legacy') { 'A /tmp/kafka-logs/meta.properties' }
    }
}
function Invoke-ComposeInfra {
    param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Arguments)
    $entry = ConvertTo-Json -InputObject $Arguments -Compress
    Add-Content -LiteralPath $env:XINFRA_TEST_TRACE -Value $entry -Encoding UTF8
    $global:LASTEXITCODE = if ($Arguments[0] -eq $env:XINFRA_TEST_FAIL) { 19 } else { 0 }
}
"""


@unittest.skipUnless(PWSH, "PowerShell 7 is required for the infrastructure entry")
class InfraStartupTests(unittest.TestCase):
    def run_startup(self, failing_command=""):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            entry_point = directory / "xinfra.ps1"
            shutil.copyfile(XINFRA, entry_point)
            (directory / "_deploy-common.ps1").write_text(STUB, encoding="utf-8")
            trace_path = directory / "compose.jsonl"
            env = os.environ.copy()
            env.update(XINFRA_TEST_TRACE=str(trace_path), XINFRA_TEST_FAIL=failing_command)
            result = subprocess.run(
                [PWSH, "-NoProfile", "-File", str(entry_point), "up"],
                env=env, capture_output=True, text=True, encoding="utf-8",
                errors="replace", timeout=30,
            )
            rows = trace_path.read_text(encoding="utf-8").splitlines() if trace_path.exists() else []
            calls = [json.loads(row) for row in rows]
            return result, calls

    def test_legacy_kafka_logs_stop_before_recreation(self):
        result, calls = self.run_startup("legacy")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(calls, [])
        self.assertIn("kafka-1", result.stderr)

    def test_failure_to_inspect_logs_stops_startup(self):
        result, calls = self.run_startup("diff")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(calls, [])

    @unittest.skipUnless(shutil.which("docker"), "Docker Compose CLI required")
    def test_all_brokers_leave_native_memory_and_use_their_own_volume(self):
        config = json.loads(subprocess.check_output([
            "docker", "compose", "-f", str(XINFRA.parent / "deploy" / "infra.yml"),
            "config", "--format", "json",
        ], timeout=30))
        for i in range(1, 4):
            broker = config["services"][f"kafka-{i}"]
            args = broker["environment"]["KAFKA_HEAP_OPTS"].split()
            self.assertIn("-Xms128m", args)
            self.assertIn("-Xmx384m", args)
            self.assertEqual(int(broker["mem_limit"]), 1024**3)
            directory = broker["environment"]["KAFKA_LOG_DIRS"]
            self.assertEqual(directory, "/var/lib/kafka/data")
            self.assertIn((f"kafkadata{i}", directory),
                          [(v["source"], v["target"]) for v in broker["volumes"]])

    def test_startup_waits_for_services_then_runs_one_shot_initializer(self):
        result, calls = self.run_startup()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(calls, [
            [
                "up", "--detach", "--wait", "--wait-timeout", "300",
                "postgres", "redis", "zookeeper", "cassandra", "kafka-1", "kafka-2",
                "kafka-3", "mailpit",
            ],
            ["run", "--rm", "--no-deps", "cassandra-init"],
            ["ps"],
        ])

    def test_failed_readiness_stops_before_initializer(self):
        result, calls = self.run_startup("up")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual([args[0] for args in calls], ["up"])
        self.assertIn("infrastructure startup failed", result.stderr)

    def test_failed_initializer_fails_startup(self):
        result, calls = self.run_startup("run")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual([args[0] for args in calls], ["up", "run"])
        self.assertIn("Cassandra keyspace setup failed", result.stderr)
