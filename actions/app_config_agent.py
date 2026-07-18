"""
actions/app_config_agent.py
Universal Application Configuration Engine for configuring software
settings dynamically across Windows, macOS, and Linux.
Implements Section 33 of the TRISHA Specification.
"""
import os
import json
import logging
from pathlib import Path
from typing import Optional, Any


def get_common_appdata_paths() -> dict:
    if os.name == 'nt':
        roaming = Path(os.environ.get('APPDATA', ''))
        local = Path(os.environ.get('LOCALAPPDATA', ''))
        return {"roaming": roaming, "local": local, "user": Path.home()}
    else:
        # macOS / Linux conventions
        return {
            "roaming": Path.home() / ".config",
            "local": Path.home() / ".local" / "share",
            "user": Path.home(),
            "mac_prefs": Path.home() / "Library" / "Preferences",
            "mac_appsup": Path.home() / "Library" / "Application Support"
        }

def read_json_config(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Remove simple C-style comments if present (common in VS Code JSONC)
            import re
            content = re.sub(r'//.*', '', content)
            content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
            return json.loads(content)
    except Exception:
        return {}

