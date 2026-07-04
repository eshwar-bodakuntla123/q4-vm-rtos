import subprocess
import sys
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[2]
MAIN_SCRIPT = PROJECT_DIR / "q4_vm" / "main.py"


def test_main_script_runs_from_project_root():
    result = subprocess.run(
        [sys.executable, str(MAIN_SCRIPT)],
        cwd=PROJECT_DIR,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert "BBB" in result.stdout
