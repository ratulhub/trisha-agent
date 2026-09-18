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

        # Bind events from the new composer
        self._win.composer.btn_send.clicked.connect(self._handle_send)
        self._win.composer.input_field.returnPressed.connect(self._handle_send)

        self._win.show()

    def _handle_send(self):
        text = self._win.composer.input_field.text().strip()
        if text and self._on_text_command:
            self._win.chat.add_message(text, is_user=True)
            self._win.composer.input_field.clear()
            self._on_text_command(text)

    # ── Polyfill Properties used by main.py ────────────────────────────────
    @property
    def muted(self) -> bool:
        return self._muted

    @muted.setter
    def muted(self, v: bool):
        self._muted = v

    @property
    def current_file(self) -> Optional[str]:
        return self._current_file

    @property
    def on_text_command(self):
        return self._on_text_command

    @on_text_command.setter
    def on_text_command(self, cb):
        self._on_text_command = cb

    # Stubs for other callbacks (Voice, Device change, etc.)
    @property
