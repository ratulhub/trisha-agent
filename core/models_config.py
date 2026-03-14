"""
core/models_config.py
Centralized model configuration and resilient client helpers for TRISHA.

Ensures all background REST operations (planning, synthesis, grounding, search)
use modern, high-speed, active models (gemini-3.5-flash-lite / gemini-3.1-flash-lite-preview)
with strict timeouts to prevent 503 tenacity retry hangs.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Optional


def _get_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


BASE_DIR = _get_base_dir()
API_CONFIG_PATH = BASE_DIR / "config" / "api_keys.json"

# Production Models
PRIMARY_FAST_MODEL = "models/gemini-3.5-flash-lite"
FALLBACK_FAST_MODEL = "models/gemini-3.1-flash-lite-preview"
LIVE_AUDIO_MODEL = "models/gemini-3.1-flash-live-preview"

