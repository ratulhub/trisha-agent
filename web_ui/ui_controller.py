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

from .window import TrishaWebWindow


class _RootShim:
    """Shim allowing `ui.root.mainloop()` to run Qt's QApplication event loop."""

    def __init__(self, app: QApplication):
        self._app = app

    def mainloop(self):
        self._app.exec()

    def protocol(self, *_):
        pass


class TrishaHTMLUI:
    """
    Drop-in replacement for TrishaUI, rendering the exact custom HTML/CSS/JS interface
    with real-time system metrics, audio visualizer, and agent controls.
    """

