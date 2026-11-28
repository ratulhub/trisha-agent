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


def _read_full_config() -> dict:
    """Read api_keys.json config dict. Returns {} on any error."""
    try:
        return json.loads(API_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


_DEFAULT_W, _DEFAULT_H = 1000, 720
_MIN_W,     _MIN_H     = 840, 600
_LEFT_W  = 156
_RIGHT_W = 345

_OS = platform.system()  # "Windows" | "Darwin" | "Linux"


class C:
    BG        = "#f8fafc"      # Ultra-clean luxury porcelain canvas
    PANEL     = "#ffffff"      # Crisp white card surface
    PANEL2    = "#f1f5f9"      # Elevated sub-surface
    BORDER    = "#cbd5e1"      # Subtle boundary border
    BORDER_B  = "#2563eb"      # Vibrant royal sapphire accent border
    BORDER_A  = "#93c5fd"      # Soft blue highlight border
    PRI       = "#1d4ed8"      # Regal Sapphire / Royal Blue
    PRI_DIM   = "#3b82f6"      # Mid azure blue
    PRI_GHO   = "#eff6ff"      # Luminous ice blue wash
    ACC       = "#0284c7"      # Vibrant Sky / Cyan
    ACC2      = "#0ea5e9"      # Bright Azure
    GREEN     = "#059669"      # Emerald green (online / listening)
    GREEN_D   = "#047857"      # Deep emerald
    RED       = "#e11d48"      # Ruby crimson
    MUTED_C   = "#94a3b8"      # Cool slate gray (muted)
    TEXT      = "#0f172a"      # High contrast obsidian / deep slate
    TEXT_DIM  = "#64748b"      # Muted slate secondary
    TEXT_MED  = "#334155"      # Medium charcoal text
    WHITE     = "#0f172a"      # High contrast dark text on light backgrounds
    DARK      = "#ffffff"      # Pristine white card header/panel background
    BAR_BG    = "#e2e8f0"      # Light track for progress bars / gauges


# Keys tied to the accent colour — status colours (ACC, GREEN, RED…) stay fixed
_HUE_LINKED = (
    "BG", "PANEL", "PANEL2", "BORDER", "BORDER_B", "BORDER_A",
    "PRI", "PRI_DIM", "PRI_GHO", "TEXT", "TEXT_DIM", "TEXT_MED",
    "WHITE", "DARK", "BAR_BG",
)
_PALETTE_DEFAULTS: dict[str, str] = {k: getattr(C, k) for k in _HUE_LINKED}

DEFAULT_UI_COLOR = _PALETTE_DEFAULTS["PRI"]


def apply_ui_accent(accent_hex: str) -> bool:
    """
    Re-derives the whole teal-family palette from the chosen accent colour
    (hue shift — brightness/saturation ratios are preserved, design stays intact).
    Painted elements (HUD, waveform, metrics) pick up the new colour on the next
    frame; stylesheet-based panels pick it up when they are rebuilt.
    """
    import colorsys

    accent_hex = (accent_hex or "").strip().lower()
    if not (accent_hex.startswith("#") and len(accent_hex) == 7):
        return False
    try:
        int(accent_hex[1:], 16)
    except ValueError:
        return False

    def _hsv(h: str) -> tuple[float, float, float]:
        r = int(h[1:3], 16) / 255
        g = int(h[3:5], 16) / 255
        b = int(h[5:7], 16) / 255
        return colorsys.rgb_to_hsv(r, g, b)

    base_h            = _hsv(_PALETTE_DEFAULTS["PRI"])[0]
    acc_h, acc_s, _av = _hsv(accent_hex)
    dh   = acc_h - base_h
    grey = acc_s < 0.08   # near-grey accent → the whole theme is desaturated

    for key, hex0 in _PALETTE_DEFAULTS.items():
        h, s, v = _hsv(hex0)
        if grey:
            s *= 0.15
        r, g, b = colorsys.hsv_to_rgb((h + dh) % 1.0, s, v)
        setattr(C, key, "#{:02x}{:02x}{:02x}".format(
            int(r * 255 + 0.5), int(g * 255 + 0.5), int(b * 255 + 0.5)))
    return True


def current_palette() -> dict[str, str]:
    """A snapshot of the accent-linked colours currently on class C."""
    return {k: getattr(C, k) for k in _HUE_LINKED}


def retheme_all_widgets(old: dict[str, str], new: dict[str, str]) -> None:
    """
    LIVE full theme change. Replaces the old palette colours with the new ones
    in EVERY widget's stylesheet across the app and repaints them. This way the
    colour change applies INSTANTLY across the whole interface — panels, buttons,
    borders included — not just the painted elements. No restart needed.
    """
    mapping = {old[k].lower(): new[k].lower()
               for k in old if old[k].lower() != new.get(k, old[k]).lower()}
    if not mapping:
        return
    app = QApplication.instance()
    if app is None:
        return
    for w in app.allWidgets():
        try:
            ss = w.styleSheet()
            if ss:
                s2 = ss
                for o, n in mapping.items():
                    if o in s2:
                        s2 = s2.replace(o, n)
                if s2 != ss:
                    w.setStyleSheet(s2)
            w.update()
        except Exception:
            pass


def qcol(h: str, a: int = 255) -> QColor:
    c = QColor(h); c.setAlpha(a); return c


# ── Windows GPU via NVML DLL (no subprocess, no console window) ──────────────
_nvml_lib: object = None   # cached ctypes DLL
_nvml_ok:  object = None   # None=untested, True=works, False=unavailable


def _nvml_gpu_windows() -> float:
    """Return NVIDIA GPU utilisation % using nvml.dll directly — zero subprocess."""
    global _nvml_lib, _nvml_ok
    if _nvml_ok is False:
        return -1.0
    try:
        import ctypes

