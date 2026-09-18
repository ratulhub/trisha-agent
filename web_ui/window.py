"""
web_ui/window.py
High-performance PySide6 Chromium WebEngine window hosting the exact TRISHA HTML interface,
with bidirectional Python <-> JavaScript bridge for real-time telemetry, live audio waveforms,
voice states, journal logging, and agent interaction.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Callable, Optional

