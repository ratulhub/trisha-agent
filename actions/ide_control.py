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

    if not ide_cmd:
        return f"Error: {ide.upper()} not found in PATH. Install or provide full path."

    # Actions
    if action == "open":
        project_path = params.get("project_path") or params.get("path") or os.getcwd()
        try:
            subprocess.Popen([ide_cmd, project_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Opened {ide.upper()} with project: {project_path}"
        except Exception as e:
            return f"Error opening {ide.upper()}: {e}"

    elif action == "open_file":
        file_path = params.get("file_path") or params.get("path")
        line_number = params.get("line")
        if not file_path:
            return "Error: 'file_path' required for open_file action."

        # VS Code / Cursor support line navigation
        if ide in ("code", "cursor") and line_number:
            file_arg = f"{file_path}:{line_number}"
        else:
            file_arg = file_path

        try:
            subprocess.Popen([ide_cmd, file_arg], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Opened file in {ide.upper()}: {file_path}"
        except Exception as e:
            return f"Error: {e}"

    elif action == "search":
        query = params.get("query") or params.get("text")
        project_path = params.get("project_path") or os.getcwd()
        if not query:
            return "Error: 'query' required for search action."

        # VS Code / Cursor search command
        if ide in ("code", "cursor"):
            try:
                subprocess.Popen([ide_cmd, project_path, "--search", query], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return f"Opened {ide.upper()} search for: {query}"
            except Exception as e:
                return f"Error: {e}"
        else:
            return f"Search not implemented for {ide}. Use open action and search manually."

