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

    try:
        proc = subprocess.run(
            cmd_stripped,
            shell=True,
            cwd=str(work_dir),
            capture_output=True,
            text=True,
            timeout=timeout,
            creationflags=creationflags,
            encoding="utf-8",
            errors="replace",
        )

        stdout_text = proc.stdout or ""
        stderr_text = proc.stderr or ""
        exit_code = proc.returncode

        output_body = []
        if stdout_text:
            output_body.append(stdout_text)
        if stderr_text:
            output_body.append(f"[STDERR]\n{stderr_text}")

        combined_output = "\n".join(output_body).strip()
        if not combined_output:
            combined_output = "(no output produced)"
        elif len(combined_output) > MAX_OUTPUT_CHARS:
            combined_output = (
                combined_output[:MAX_OUTPUT_CHARS]
                + f"\n\n... [Output truncated: {len(combined_output)} chars total] ..."
            )

        # Redact secrets (Section 41)
        for pattern in (
            r"AIza[0-9A-Za-z-_]{35}",
            r"gh[pousr]_[0-9A-Za-z]{36}",
            r"sk-[a-zA-Z0-9]{20,48}",
            r"-----BEGIN\s+(RSA\s+)?PRIVATE\s+KEY-----[\s\S]+?-----END\s+(RSA\s+)?PRIVATE\s+KEY-----",
        ):
            combined_output = re.sub(pattern, "[REDACTED_SECRET]", combined_output)

        status_str = "SUCCESS" if exit_code == 0 else f"FAILED (exit code {exit_code})"
        return (
            f"Command: {cmd_stripped}\n"
            f"Directory: {work_dir}\n"
            f"Status: {status_str}\n"
            f"Output:\n{combined_output}"
        )

