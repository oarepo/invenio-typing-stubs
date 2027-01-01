import subprocess
import sys
from pathlib import Path


def test_ty():
    """Run ty on all stubs. Rules are configured in pyproject.toml."""
    subprocess.check_call(
        [sys.executable, "-m", "ty", "check", "--python", sys.executable, "src"],
        cwd=Path(__file__).parent.parent,
    )
