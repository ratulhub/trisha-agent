"""
web_ui/ui_controller.py
The high-level UI controller bridging main.py's TrishaLive with TrishaWebWindow.
Implements the complete TrishaUI protocol as a drop-in replacement.
"""
from __future__ import annotations

import sys
import time
from typing import Callable, Optional

from PySide6.QtWidgets import QApplication

