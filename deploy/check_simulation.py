"""Verify the Sprint 1 simulation container from the running core container."""
import json
import math
from pathlib import Path
import subprocess
import sys


DEPLOY = Path(__file__).resolve().parent
COMPOSE = ["compose", "-f", "compose.core.yml", "-f", "compose.simulation.yml"]
CASE = "two-bus-20kv-v1"


def docker(*args, body=None):
    result = subprocess.run(
        ["docker", *args], cwd=DEPLOY, input=body, capture_output=True,
        encoding="utf-8", timeout=30, check=True,
    )
    return result.stdout.strip()


def request(path, case_id=None):
    command = [
        *COMPOSE, "exec", "-T", "core", "curl", "--silent", "--show-error",
        "--noproxy", "*", "--connect-timeout", "2", "--max-time", "5",
        "--write-out", r"\n%{http_code}", f"http://simulation:8080{path}",
    ]
    body = None
    if case_id is not None:
        command.extend(["--header", "Content-Type: application/json", "--data-binary", "@-"])
        body = json.dumps({"caseId": case_id})
    response, code = docker(*command, body=body).rsplit("\n", 1)
    print(f"{path} {case_id or ''} HTTP {code}")
    return int(code), json.loads(response)


def check_values(rows, field, expected, tolerance):
    if not isinstance(rows, list) or len(rows) != len(expected):
        raise ValueError(f"Unexpected row count for {field}")
    if not all(isinstance(row, dict) and set(row) == {"id", field}
               and isinstance(row["id"], str) for row in rows):
        raise ValueError(f"Unexpected fields for {field}")
    actual = {row["id"]: row[field] for row in rows}
    if actual.keys() != expected.keys():
        raise ValueError(f"Unexpected or duplicate IDs for {field}")
    for name, reference in expected.items():
        value = actual[name]
        if type(value) not in (float, int) or not math.isclose(
            value, reference, abs_tol=tolerance, rel_tol=0
        ):
            raise ValueError(f"{name} {field} outside the expected range")


def check_result(result):
    # G0 v1 internal responses omit the runId added by core.
    if not isinstance(result, dict) or set(result) != {"caseId", "converged", "buses", "lines"}:
        raise ValueError("Unexpected internal response fields")
    if result.get("caseId") != CASE or result.get("converged") is not True:
        raise ValueError("Wrong case or solver failed to converge")
    reference = {"BUS-SLACK": 1.0, "BUS-LOAD": 0.9991989968543008}
    check_values(result["buses"], "voltagePu", reference, 1e-8)
    check_values(result["lines"], "loadingPercent", {"LINE-1": 30.162729307766934}, 1e-5)


def main():
    container = docker(*COMPOSE, "ps", "-q", "simulation")
    if not container:
        raise ValueError("Start the simulation service first")
    health = docker("inspect", "--format", "{{.State.Health.Status}}", container)
    ports = json.loads(docker("inspect", "--format", "{{json .NetworkSettings.Ports}}", container))
    networks = docker(
        "inspect", "--format", "{{range $n, $_ := .NetworkSettings.Networks}}{{$n}} {{end}}", container
    )
    if health != "healthy" or networks != "sconnect_net" or any(ports.values()):
        raise ValueError("Expected healthy simulation on sconnect_net with no published ports")
    print(f"simulation: {health}, network={networks}, published ports=0")
    code, response = request("/health")
    if code != 200 or response.get("status") != "ok":
        raise ValueError("Unexpected health response")
    code, result = request("/simulate", CASE)
    if code != 200:
        raise ValueError("Simulation request failed")
    check_result(result)
    for key in ("buses", "lines"):
        print(key, json.dumps(result[key], allow_nan=False))
    code, error = request("/simulate", "missing")
    if code != 404 or error["error"]["code"] != "UNKNOWN_CASE":
        raise ValueError("Unknown case did not return 404 UNKNOWN_CASE")
    print("PASS core container to simulation (HTTP, fixed case, UNKNOWN_CASE)")
    print(docker("stats", "--no-stream", "--format", "{{.Name}} CPU={{.CPUPerc}} memory={{.MemUsage}}", container))


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(f"Docker command failed ({exc.returncode}): {exc.stderr.strip()}")
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit(f"Simulation check failed: {exc}")
