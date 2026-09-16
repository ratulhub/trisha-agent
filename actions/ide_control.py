"""
actions/ide_control.py
Universal IDE and Editor Control: VS Code, Cursor, JetBrains, Sublime, Notepad++.
Implements Section 19 of the TRISHA Specification.
"""
import subprocess
import shutil
import os
from pathlib import Path
from typing import Optional


def ide_control(parameters: dict = None, player=None) -> str:
    """Control IDEs and editors programmatically."""
    params = parameters or {}
    action = params.get("action", "").lower()
    ide = params.get("ide", "code").lower()  # Default to VS Code

    if not action:
        return "Error: 'action' parameter required (open, open_file, search, run, debug, settings)."

    # IDE executable discovery
    ide_commands = {
        "code": ["code", "code-insiders"],
        "cursor": ["cursor"],
        "pycharm": ["pycharm", "pycharm-community", "pycharm-professional"],
        "webstorm": ["webstorm"],
        "intellij": ["idea", "idea-ultimate", "idea-community"],
        "sublime": ["subl", "sublime_text"],
        "notepad++": ["notepad++", "notepad++.exe"],
        "vim": ["vim", "nvim"],
        "emacs": ["emacs"],
    }

    ide_cmd = None
    for candidate in ide_commands.get(ide, []):
        if shutil.which(candidate):
            ide_cmd = candidate
            break

