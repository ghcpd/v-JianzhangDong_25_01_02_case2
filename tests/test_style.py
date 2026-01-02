import subprocess
import sys


def test_flake8_no_issues():
    """Fail the test if flake8 reports any style/linting problems."""
    res = subprocess.run(
        [sys.executable, "-m", "flake8", "."],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
    assert res.returncode == 0, "flake8 found style issues"
