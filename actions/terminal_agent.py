"""
actions/terminal_agent.py
Universal Terminal Agent & Process Supervision for TRISHA.

Enables safe command execution, persistent working directory tracking,
live process management, and network awareness.
Auto-discovered by core/action_loader.py.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Optional

try:
    from computer import get_computer_provider
    _PROVIDER_AVAILABLE = True
except Exception:
    _PROVIDER_AVAILABLE = False


def _get_workspace_root() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


_CURRENT_CWD: Path = _get_workspace_root()
MAX_OUTPUT_CHARS = 30000


def _execute_command(
    command: str,
    cwd: Optional[str] = None,
    timeout: float = 30.0,
) -> str:
    global _CURRENT_CWD

    cmd_stripped = command.strip()
    if not cmd_stripped:
        return "Error: Empty command provided."

    # Handle 'cd' command directly to persist state across invocations
    if cmd_stripped == "cd" or cmd_stripped.startswith("cd ") or cmd_stripped.startswith("cd\t"):
        parts = cmd_stripped.split(maxsplit=1)
        if len(parts) == 1 or not parts[1].strip():
            target_dir = Path.home()
        else:
            raw_path = parts[1].strip().strip('"').strip("'")
            if os.path.isabs(raw_path):
                target_dir = Path(raw_path).resolve()
            else:
                target_dir = (_CURRENT_CWD / raw_path).resolve()

        if target_dir.is_dir():
            _CURRENT_CWD = target_dir
            return f"Changed directory to: {_CURRENT_CWD}"
        else:
            return f"Error: Directory does not exist: {target_dir}"

    # Determine execution directory
    work_dir = _CURRENT_CWD
    if cwd:
        custom_dir = Path(cwd).expanduser().resolve()
        if custom_dir.is_dir():
            work_dir = custom_dir
        else:
            return f"Error: Specified cwd does not exist: {custom_dir}"

    timeout = max(1.0, min(float(timeout), 120.0))

    creationflags = 0
    if sys.platform == "win32":
        creationflags = subprocess.CREATE_NO_WINDOW

