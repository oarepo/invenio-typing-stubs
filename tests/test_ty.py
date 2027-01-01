"""Checks the stubs, and code that uses them, with ty. Its rules are in pyproject.toml."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent


def check(path: str) -> None:
    command = [sys.executable, "-m", "ty", "check", "--python", sys.executable, "--extra-search-path", "src", path]
    subprocess.run(command, cwd=ROOT, check=True, timeout=300)


def test_stubs() -> None:
    check("src")


def test_usage() -> None:
    check("tests/usage.py")
