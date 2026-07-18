# actions/agent_task.py
"""
Bounded Stateful Agent Controller (AgentTaskController) for TRISHA.

Solves the Gemini Live turn-completion trap by orchestrating the entire
multi-step autonomous loop (Planning -> Execution -> Verification -> Recovery -> Synthesis)
inside the tool call before returning the final verified response.

Auto-discovered by core/action_loader.py.
"""
from __future__ import annotations

import enum
import json
import re
import sys
import time
import traceback
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

from core.models_config import safe_generate_content


def _get_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


BASE_DIR = _get_base_dir()
API_CONFIG_PATH = BASE_DIR / "config" / "api_keys.json"


def _get_api_key() -> str:
    try:
        with open(API_CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f).get("gemini_api_key", "")
    except Exception:
        return ""

