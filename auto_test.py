import os
import platform
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")


def ensure_log_dir():
    os.makedirs(LOG_DIR, exist_ok=True)


def run_command(command):
    proc = subprocess.run(command, shell=True)
    return proc.returncode


def detect_environment():
    # Detect Docker by presence of /.dockerenv or environment variables
    if os.path.exists("/.dockerenv"):
        return "docker"
    sys = platform.system().lower()
    if sys == "windows":
        return "windows"
    return "unix"


def main():
    ensure_log_dir()
    env = detect_environment()
    start_time = datetime.utcnow().isoformat() + "Z"

    if env == "windows":
        cmd = "run_test.bat"
    else:
        cmd = "bash run_test.sh"

    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        fh.write(f"[{start_time}] Running tests for environment: {env}\n")
        fh.flush()

        result = subprocess.run(
            cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
        )
        output = result.stdout.decode(errors="replace")
        fh.write(output + "\n")

        if result.returncode == 0:
            fh.write("TEST PASSED\n")
            print("TEST PASSED")
            return 0
        fh.write("TEST FAILED\n")
        print("TEST FAILED")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
