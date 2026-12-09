import shutil
import subprocess
import sys

from docket_board import main

EXPECTED = "Docket Board: coming soon."


def test_main_prints_message(capsys):
    main()
    assert capsys.readouterr().out.strip() == EXPECTED


def test_python_dash_m():
    result = subprocess.run(
        [sys.executable, "-m", "docket_board"],
        capture_output=True, text=True, check=True,
    )
    assert result.stdout.strip() == EXPECTED


def test_console_script():
    exe = shutil.which("docket-board")
    assert exe is not None, "docket-board console script is not installed"
    result = subprocess.run([exe], capture_output=True, text=True, check=True)
    assert result.stdout.strip() == EXPECTED
