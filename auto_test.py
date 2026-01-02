#!/usr/bin/env python3
"""Run the appropriate test script and log results.

Detects Windows vs POSIX/Docker and runs the corresponding
test command. Captures stdout/stderr and writes to
`logs/test_run.log` with a final status line.
"""

import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")


def in_docker() -> bool:
    # Check for common Docker indicators
    if os.path.exists("/.dockerenv"):
        return True
    try:
        with open("/proc/1/cgroup", "rt") as fh:
            content = fh.read()
            if "docker" in content or "containerd" in content:
                return True
    except Exception:
        pass
    return False


def main() -> int:
    os.makedirs(LOG_DIR, exist_ok=True)

    system = platform.system()
    if system == "Windows":
        cmd = ["cmd", "/c", "run_test.bat"]
    else:
        # treat Docker as POSIX which will run run_test.sh
        cmd = ["/bin/bash", "run_test.sh"]

    if in_docker():
        cmd = ["/bin/bash", "run_test.sh"]

    start_time = datetime.utcnow().isoformat() + "Z"

    with open(LOG_FILE, "a", encoding="utf-8") as logfh:
        logfh.write(f"\n===== TEST RUN START: {start_time} =====\n")
        cmd_str = " ".join(cmd)
        logfh.write(f"Running command: {cmd_str}\n")

        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

        logfh.write(proc.stdout)

        end_time = datetime.utcnow().isoformat() + "Z"
        if proc.returncode == 0:
            logfh.write(
                f"===== TEST RUN END: {end_time} - TEST PASSED =====\n"
            )
            print("TEST PASSED")
            return 0
        else:
            logfh.write(
                f"===== TEST RUN END: {end_time} - TEST FAILED "
                f"(exit code {proc.returncode}) =====\n"
            )
            print("TEST FAILED")
            return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
