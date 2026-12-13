"""Capture a deployment or validation command independently of the TDD runner."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import time


REPO = Path(__file__).resolve().parent.parent
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")


def capture(destination, workspace, command, timeout):
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=workspace, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=workspace))
    destination.mkdir(parents=True, exist_ok=False)
    metadata_path = destination / "command.json"
    metadata = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "cwd": str(workspace),
        "commit": commit,
        "dirty": dirty,
        "command": command,
        "timeout_seconds": timeout,
        "status": "running",
        "exit_code": None,
        "stdout": "stdout.txt",
        "stderr": "stderr.txt",
    }
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    started = time.monotonic()
    with (destination / "stdout.txt").open("wb") as stdout, (destination / "stderr.txt").open("wb") as stderr:
        try:
            result = subprocess.run(command, cwd=workspace, stdout=stdout, stderr=stderr, timeout=timeout)
        except subprocess.TimeoutExpired:
            metadata["status"] = "timeout"
            return_code = 124
        except KeyboardInterrupt:
            metadata["status"] = "interrupted"
            return_code = 130
        except OSError as error:
            metadata["status"] = "launch_error"
            stderr.write(str(error).encode("utf-8", errors="replace"))
            return_code = 125
        else:
            return_code = result.returncode
            metadata["exit_code"] = return_code
            metadata["status"] = "passed" if return_code == 0 else "failed"
        finally:
            metadata["elapsed_seconds"] = round(time.monotonic() - started, 3)
            metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return return_code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, help="sprint-N/task-ID/run-ID, relative to records")
    parser.add_argument("--name", required=True, help="unique command label within the run")
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("command", nargs=argparse.REMAINDER, help="executable and arguments after --")
    args = parser.parse_args()
    parts = args.run.split("/")
    valid_run = len(parts) == 3 and re.fullmatch(r"sprint-[1-9][0-9]*", parts[0])
    if not valid_run or not all(LABEL.fullmatch(part) for part in [*parts[1:], args.name]):
        parser.error("use sprint-N/task-ID/run-ID and an alphanumeric command label (hyphen/underscore allowed)")
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command or args.timeout <= 0:
        parser.error("a command and positive timeout are required")
    destination = REPO.joinpath("records", *parts, "raw", args.name)
    try:
        result = capture(destination, REPO, command, args.timeout)
    except (OSError, subprocess.SubprocessError) as exc:
        parser.exit(2, f"Capture failed: {exc}\n")
    print(destination.relative_to(REPO).as_posix())
    return result


if __name__ == "__main__":
    raise SystemExit(main())
