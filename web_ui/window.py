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

import psutil
from PySide6.QtCore import (
    QObject,
    QSize,
    Qt,
    QTimer,
    QUrl,
    Signal,
    Slot,
)
from PySide6.QtGui import QIcon
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineCore import QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)


class DragDropWebView(QWebEngineView):
    """QWebEngineView with native Windows Explorer drag-and-drop file support."""

    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls():
            e.acceptProposedAction()
        else:
            super().dragEnterEvent(e)

