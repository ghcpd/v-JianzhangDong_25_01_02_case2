import os
import platform
import shlex
import subprocess
from datetime import datetime

LOG_DIR = os.path.join("logs")
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")

os.makedirs(LOG_DIR, exist_ok=True)


def _run_command(cmd: str) -> int:
    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        ts = datetime.utcnow().isoformat()
        fh.write("\n---\n")
        fh.write(f"[{ts}] Running: ")
        fh.write(cmd)
        fh.write("\n")
        proc = subprocess.run(
            shlex.split(cmd),
            stdout=fh,
            stderr=subprocess.STDOUT,
        )
        fh.write(f"[{datetime.utcnow().isoformat()}] Exit code: ")
        fh.write(str(proc.returncode))
        fh.write("\n")
    return proc.returncode


def detect_environment() -> str:
    system = platform.system()
    # crude docker detection
    if os.path.exists("/.dockerenv"):
        return "docker"
    try:
        with open("/proc/1/cgroup", "r", encoding="utf-8") as f:
            if "docker" in f.read():
                return "docker"
    except Exception:
        pass
    if system == "Windows":
        return "windows"
    return "unix"


def main() -> int:
    env = detect_environment()
    if env == "windows":
        cmd = "run_test.bat"
    else:
        cmd = "./run_test.sh"

    rc = _run_command(cmd)
    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        status = "TEST PASSED" if rc == 0 else "TEST FAILED"
        ts = datetime.utcnow().isoformat()
        fh.write(f"[{ts}] ")
        fh.write(status)
        fh.write("\n")
    print(status)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
