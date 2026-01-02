#!/usr/bin/env python3

import os
import platform
import subprocess
import datetime


def is_docker():
    """Check if running in Docker container."""
    try:
        with open('/proc/1/cgroup', 'r') as f:
            return 'docker' in f.read()
    except FileNotFoundError:
        return False


def detect_environment():
    """Detect the operating system and if in Docker."""
    system = platform.system().lower()
    docker = is_docker()
    return system, docker


def run_test_script(script_path):
    """Run the test script and return output."""
    try:
        result = subprocess.run([script_path], capture_output=True,
                                text=True, shell=True)
        return result.stdout + result.stderr, result.returncode == 0
    except Exception as e:
        return str(e), False


def main():
    system, docker = detect_environment()
    timestamp = datetime.datetime.now().isoformat()

    # Determine which script to run
    if system == 'windows':
        script = 'run_test.bat'
    else:  # linux, darwin (macOS)
        script = './run_test.sh'

    # Run the test
    output, success = run_test_script(script)

    # Prepare log entry
    status = "TEST PASSED" if success else "TEST FAILED"
    log_entry = (f"[{timestamp}] Environment: {system}, Docker: {docker}\n"
                 f"{output}{status}\n\n")

    # Ensure logs directory exists
    os.makedirs('logs', exist_ok=True)

    # Append to log file
    with open('logs/test_run.log', 'a') as f:
        f.write(log_entry)

    print(log_entry.strip())


if __name__ == "__main__":
    main()
