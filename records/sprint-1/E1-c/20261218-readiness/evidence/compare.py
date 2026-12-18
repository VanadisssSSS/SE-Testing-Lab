"""Run in the repo root. Real HTTP on random ports, simulated Compose and Core."""
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import subprocess
import tempfile
import threading
import time

BASE = "c049f1fa7b187125f7f9f1f9151f46c0272ac376"
PATH = "/api/noauth/setup/state"
WRAPPER = r'''
function docker {
    $global:LASTEXITCODE = 0
    if ($args -contains 'core') { New-Item -ItemType File -Path core.flag | Out-Null }
    if ($args -contains 'console') { New-Item -ItemType File -Path console.flag | Out-Null }
}
& ./environment.ps1 up
'''


def compare(version, source):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        begin = None

        def elapsed():
            return int((time.monotonic() - begin) * 1000)

        def query(port):
            client = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
            try:
                client.request("GET", PATH)
                response = client.getresponse()
                return response.status, response.read()
            finally:
                client.close()

        class Endpoint(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_GET(self):
                if self.path != PATH:
                    self.send_error(404)
                    return
                if self.server is proxy:
                    status, body = query(core.server_port)
                elif begin is None or elapsed() < 1600:
                    status, body = 503, b"{}"
                else:
                    status, body = 200, b'{"status":"READY"}'
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)

        with ThreadingHTTPServer(("127.0.0.1", 0), Endpoint) as core, \
             ThreadingHTTPServer(("127.0.0.1", 0), Endpoint) as proxy:
            for srv in (core, proxy):
                threading.Thread(target=srv.serve_forever, args=(0.05,), daemon=True).start()
            ports = {"28280": core.server_port, "28100": proxy.server_port}
            (root / "environment.ps1").write_text(
                re.sub(r"\b(28280|28100)\b", lambda m: str(ports[m[0]]), source), encoding="utf-8")
            first = {}
            pending = {"core": 0, "console": 0}
            console_start = None
            with subprocess.Popen(["pwsh", "-NoProfile", "-Command", WRAPPER], cwd=root,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as proc:
                try:
                    deadline = time.monotonic() + 35
                    while time.monotonic() < deadline and len(first) < 2:
                        if (root / "core.flag").exists():
                            if begin is None:
                                begin = time.monotonic()
                            for key, srv in (("core", core), ("console", proxy)):
                                if key in first or not (root / (key + ".flag")).exists():
                                    continue
                                if key == "console" and console_start is None:
                                    console_start = elapsed()
                                status, body = query(srv.server_port)
                                if status == 200 and json.loads(body).get("status") == "READY":
                                    first[key] = elapsed()
                                else:
                                    pending[key] += 1
                        time.sleep(0.1)
                    output = proc.communicate(timeout=8)[0]
                finally:
                    if proc.poll() is None:
                        proc.kill()
                assert proc.returncode == 0 and len(first) == 2, output
                print(version, "first_READY_ms", first, "console_start_ms", console_start,
                      "pre_ready_samples", pending)
                print(output.strip())
                if version == "simultaneous":
                    assert pending["console"] > 0
                else:
                    assert console_start >= 1600 and pending["console"] == 0
            core.shutdown()
            proxy.shutdown()


compare("simultaneous", subprocess.check_output(
    ["git", "show", BASE + ":deploy/environment.ps1"]).decode("utf-8"))
compare("ordered", Path("deploy/environment.ps1").read_text(encoding="utf-8"))
