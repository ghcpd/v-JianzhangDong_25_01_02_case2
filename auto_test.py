"""Auto test runner.

Detect the current environment, run the appropriate test script and
log the output to `logs/test_run.log`.
"""
import os
import platform
import subprocess
import sys
from datetime import datetime

LOG_PATH = os.path.join("logs", "test_run.log")


def ensure_logs_dir() -> None:
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)


def detect_environment() -> str:
    system = platform.system()
    # crude docker detection
    if os.path.exists("/.dockerenv"):
        return "docker"
    try:
        with open("/proc/1/cgroup", "rt") as f:
            if "docker" in f.read():
                return "docker"
    except Exception:
        pass
    if system == "Windows":
        return "windows"
    return "unix"


def run_tests_for_env(env: str) -> int:
    if env == "windows":
        cmd = ["cmd.exe", "/c", "run_test.bat"]
    else:
        cmd = ["bash", "run_test.sh"]

    proc = subprocess.run(cmd, capture_output=True, text=True)

    ensure_logs_dir()
    ts = datetime.utcnow().isoformat() + "Z"
    with open(LOG_PATH, "a", encoding="utf-8") as fh:
        fh.write(f"[{ts}] Running: {' '.join(cmd)}\n")
        fh.write(proc.stdout)
        fh.write(proc.stderr)
        fh.write("\n")
        if proc.returncode == 0:
            fh.write(f"[{ts}] TEST PASSED\n")
        else:
            fh.write(f"[{ts}] TEST FAILED (exit_code={proc.returncode})\n")

    return proc.returncode


def main() -> None:
    env = detect_environment()
    print(f"Detected environment: {env}")
    code = run_tests_for_env(env)
    if code == 0:
        print("TEST PASSED")
        sys.exit(0)
    print("TEST FAILED")
    sys.exit(1)


if __name__ == "__main__":
    main()
