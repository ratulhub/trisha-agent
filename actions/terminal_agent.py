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

