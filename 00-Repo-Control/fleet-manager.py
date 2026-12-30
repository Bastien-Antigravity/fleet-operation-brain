#!/usr/bin/env python
# coding:utf-8

"""
ESSENTIAL PROCESS:
Backward-compatible execution forwarder for fleet-manager.
Delegates to canonical fleet-commander implementation in 08-Squad-Agent.

DATA FLOW:
1. Forwards CLI execution to `python3 08-Squad-Agent/main.py fleet-commander "$@"`.

KEY PARAMETERS:
- sys.argv: Command-line arguments forwarded to target script.
"""

from pathlib import Path as pathPath
from subprocess import run as subprocessRun
from sys import argv as sysArgv, exit as sysExit, platform as sysPlatform, stderr as sysStderr

# -----------------------------------------------------------------------------------------------


def main() -> None:
    current = pathPath(__file__).resolve().parent
    vault_root = current.parents[1]
    squad_dir = vault_root / "08-Squad-Agent"
    main_py = squad_dir / "main.py"

    candidates = (
        (squad_dir / ".venv" / "Scripts" / "python.exe",)
        if sysPlatform == "win32"
        else (squad_dir / ".venv" / "bin" / "python", squad_dir / ".venv" / "bin" / "python3")
    )
    venv_py = next((c for c in candidates if c.is_file()), None)
    if venv_py is None:
        sysStderr.write(
            f"ERROR: Missing local virtual environment at {squad_dir / '.venv'}. "
            f"Run 'make -C \"{squad_dir}\" setup' first.\n"
        )
        sysExit(1)

    cmd = [str(venv_py), str(main_py), "fleet-commander"] + sysArgv[1:]
    sysExit(subprocessRun(cmd).returncode)

if __name__ == "__main__":
    main()
