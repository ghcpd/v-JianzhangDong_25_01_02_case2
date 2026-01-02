#!/usr/bin/env python3
"""
Auto Test Script - Automatic environment detection and test execution
This script detects the current environment and runs appropriate test scripts.
"""

import os
import platform
import subprocess
import sys
from datetime import datetime


class AutoTestRunner:
    """Handles automatic environment detection and test execution."""

    def __init__(self):
        self.os_type = self._detect_os()
        self.is_docker = self._detect_docker()
        self.log_dir = "logs"
        self.log_file = os.path.join(self.log_dir, "test_run.log")

    def _detect_os(self) -> str:
        """Detect the current operating system."""
        system = platform.system().lower()
        if system == "windows":
            return "windows"
        elif system in ("linux", "darwin"):
            return "unix"
        return "unknown"

    def _detect_docker(self) -> bool:
        """Check if running inside a Docker container."""
        return os.path.isfile("/.dockerenv")

    def _setup_logging(self) -> None:
        """Create logs directory if it doesn't exist."""
        os.makedirs(self.log_dir, exist_ok=True)

    def _log(self, message: str) -> None:
        """Log message to both console and file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {message}"
        print(log_message)
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_message + "\n")

    def _clear_log(self) -> None:
        """Clear the log file at the start of a new test run."""
        with open(self.log_file, "w", encoding="utf-8") as f:
            f.write("")

    def run_tests(self) -> int:
        """Run tests based on detected environment."""
        self._setup_logging()
        self._clear_log()

        self._log(f"Starting test run...")
        self._log(f"Detected OS: {self.os_type}")
        self._log(f"Running in Docker: {self.is_docker}")
        self._log("-" * 80)

        try:
            if self.os_type == "windows":
                return self._run_windows_tests()
            elif self.os_type == "unix":
                return self._run_unix_tests()
            else:
                self._log("ERROR: Unknown operating system detected")
                self._log("TEST FAILED")
                return 1
        except Exception as e:
            self._log(f"ERROR: Exception occurred: {str(e)}")
            self._log("TEST FAILED")
            return 1

    def _run_windows_tests(self) -> int:
        """Run tests on Windows using run_test.bat."""
        self._log("Running tests on Windows platform...")
        self._log("Executing: run_test.bat")

        try:
            result = subprocess.run(
                ["cmd.exe", "/c", "run_test.bat"],
                capture_output=True,
                text=True,
                timeout=300,
            )

            # Log output
            if result.stdout:
                self._log(result.stdout)
            if result.stderr:
                self._log(f"STDERR: {result.stderr}")

            if result.returncode == 0:
                self._log("-" * 80)
                self._log("TEST PASSED")
                return 0
            else:
                self._log("-" * 80)
                self._log("TEST FAILED")
                return 1

        except subprocess.TimeoutExpired:
            self._log("ERROR: Test execution timed out (5 minutes)")
            self._log("TEST FAILED")
            return 1
        except FileNotFoundError:
            self._log("ERROR: run_test.bat not found")
            self._log("TEST FAILED")
            return 1

    def _run_unix_tests(self) -> int:
        """Run tests on Unix (Linux/macOS) using run_test.sh."""
        self._log("Running tests on Unix platform (Linux/macOS)...")
        self._log("Executing: bash run_test.sh")

        try:
            # Make script executable
            os.chmod("run_test.sh", 0o755)

            result = subprocess.run(
                ["bash", "run_test.sh"],
                capture_output=True,
                text=True,
                timeout=300,
            )

            # Log output
            if result.stdout:
                self._log(result.stdout)
            if result.stderr:
                self._log(f"STDERR: {result.stderr}")

            if result.returncode == 0:
                self._log("-" * 80)
                self._log("TEST PASSED")
                return 0
            else:
                self._log("-" * 80)
                self._log("TEST FAILED")
                return 1

        except subprocess.TimeoutExpired:
            self._log("ERROR: Test execution timed out (5 minutes)")
            self._log("TEST FAILED")
            return 1
        except FileNotFoundError:
            self._log("ERROR: run_test.sh not found")
            self._log("TEST FAILED")
            return 1

    def print_summary(self) -> None:
        """Print test summary."""
        self._log("-" * 80)
        self._log(f"Test run completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self._log(f"Logs saved to: {self.log_file}")


def main() -> int:
    """Main entry point."""
    runner = AutoTestRunner()
    exit_code = runner.run_tests()
    runner.print_summary()
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
