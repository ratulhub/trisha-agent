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
    def mainloop(self):
        self._app.exec()
    def protocol(self, *_):
        pass

class PremiumTrishaUI:
    """Drop-in replacement for the original TrishaUI."""
    def __init__(self, face_path: str = None, size=None):
        self._app = QApplication.instance() or QApplication(sys.argv)
        self._app.setStyle("Fusion")
        self._win = TrishaMainWindow()
        self.root = _RootShim(self._app)

        # State vars replacing old properties
        self._muted = False
        self._current_file = None
        self._on_text_command = None

