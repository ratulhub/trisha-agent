"""
premium_ui/wrapper.py
Shim interface mirroring the old `TrishaUI` API to allow drop-in
replacement of the massive `ui.py` with our new modular Premium Frontend.
"""
from typing import Callable, Optional
import sys
from PySide6.QtWidgets import QApplication
from .main_window import TrishaMainWindow

class _RootShim:
    def __init__(self, app: QApplication):
        self._app = app
