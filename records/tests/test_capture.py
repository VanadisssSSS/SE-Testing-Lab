import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


source = Path(__file__).resolve().parents[1] / "capture.py"
spec = importlib.util.spec_from_file_location("capture", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CaptureTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.workspace = Path(sandbox.name)
        self.destination = self.workspace / "raw" / "command"
        git = patch.object(module.subprocess, "check_output", side_effect=["test-sha\n", " M test\n"])
        self.addCleanup(git.stop)
        git.start()

    def metadata(self):
        return json.loads((self.destination / "command.json").read_text(encoding="utf-8"))

    def test_nonzero_exit_retains_both_streams(self):
        command = [sys.executable, "-c", "import sys; print('out'); print('err', file=sys.stderr); sys.exit(7)"]
        self.assertEqual(module.capture(self.destination, self.workspace, command, 10), 7)
        self.assertEqual(self.metadata()["exit_code"], 7)
        self.assertEqual(self.metadata()["status"], "failed")
        self.assertEqual(self.metadata()["commit"], "test-sha")
        self.assertTrue(self.metadata()["dirty"])
        self.assertEqual((self.destination / "stdout.txt").read_text().strip(), "out")
        self.assertEqual((self.destination / "stderr.txt").read_text().strip(), "err")

    def test_timeout_preserves_partial_output(self):
        def time_out(command, *, cwd, stdout, stderr, timeout):
            stdout.write(b"partial")
            raise subprocess.TimeoutExpired(command, timeout)

        with patch.object(module.subprocess, "run", side_effect=time_out):
            self.assertEqual(module.capture(self.destination, self.workspace, ["example"], 1), 124)
        self.assertEqual(self.metadata()["status"], "timeout")
        self.assertIsNone(self.metadata()["exit_code"])
        self.assertEqual((self.destination / "stdout.txt").read_bytes(), b"partial")

    def test_launch_error_records_reason(self):
        with patch.object(module.subprocess, "run", side_effect=FileNotFoundError("missing example")):
            self.assertEqual(module.capture(self.destination, self.workspace, ["example"], 1), 125)
        self.assertEqual(self.metadata()["status"], "launch_error")
        self.assertIn("missing example", (self.destination / "stderr.txt").read_text())

    def test_existing_run_cannot_be_overwritten(self):
        self.destination.mkdir(parents=True)
        original = self.destination / "stdout.txt"
        original.write_text("original", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            module.capture(self.destination, self.workspace, ["example"], 1)
        self.assertEqual(original.read_text(encoding="utf-8"), "original")
