from __future__ import annotations

import json
import math
import os
import platform
import random
import subprocess
import sys
import threading
import time
from pathlib import Path

import psutil

if platform.system() == "Windows":
    _WIN_HIDE: dict = {"creationflags": subprocess.CREATE_NO_WINDOW}
else:
    _WIN_HIDE: dict = {}

try:
    from PySide6.QtCore import (
        QEasingCurve, QMimeData, QObject, QParallelAnimationGroup, QPointF,
        QPropertyAnimation, QRect, QRectF, QSize, Qt, QTimer, QUrl, Signal as pyqtSignal,
    )
    from PySide6.QtGui import (
        QBrush, QColor, QConicalGradient, QDragEnterEvent, QDropEvent, QFont,
        QFontDatabase, QKeySequence, QLinearGradient, QPainter, QPainterPath,
        QPen, QPixmap, QRadialGradient, QShortcut,
    )
    from PySide6.QtWidgets import (
        QApplication, QComboBox, QFileDialog, QFrame, QHBoxLayout, QLabel, QLineEdit,
        QMainWindow, QPushButton, QScrollArea, QSizePolicy, QSplitter,
        QStackedWidget, QTextEdit, QVBoxLayout, QWidget, QProgressBar,
    )
except ImportError:
    from PyQt6.QtCore import (
        QEasingCurve, QMimeData, QObject, QParallelAnimationGroup, QPointF,
        QPropertyAnimation, QRect, QRectF, QSize, Qt, QTimer, QUrl, pyqtSignal,
    )
    from PyQt6.QtGui import (
        QBrush, QColor, QConicalGradient, QDragEnterEvent, QDropEvent, QFont,
        QFontDatabase, QKeySequence, QLinearGradient, QPainter, QPainterPath,
        QPen, QPixmap, QRadialGradient, QShortcut,
    )
    from PyQt6.QtWidgets import (
        QApplication, QComboBox, QFileDialog, QFrame, QHBoxLayout, QLabel, QLineEdit,
        QMainWindow, QPushButton, QScrollArea, QSizePolicy, QSplitter,
        QStackedWidget, QTextEdit, QVBoxLayout, QWidget, QProgressBar,
    )

# ── Trisha AI Assistant ───────────────────────────────────────────────────────
APP_VERSION  = "TRISHA AI"
APP_PROTOCOL = "EXECUTIVE"

def _base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent

BASE_DIR   = _base_dir()
CONFIG_DIR = BASE_DIR / "config"
API_FILE   = CONFIG_DIR / "api_keys.json"

