"""
premium_ui/audio_visualizer.py
Trisha Super Premium Audio Visualizer.
Uses extremely thin ribbons, bezier splines, and fluid micro-amplitude motion.
Replaces typical bars/waveforms with an organic, fast, GPU-friendly rendering.
"""
import math
import random
import time
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QTimer, QPointF
from PySide6.QtGui import QPainter, QPainterPath, QColor, QPen, QBrush

class FlowingVisualizer(QWidget):
    """
    Organic bezier-spline ribbon visualizer indicating Trisha's audio state.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, False)

        # Audio / State
        self.mode = "IDLE"   # IDLE, LISTENING, THINKING, SPEAKING, ERROR
        self.amplitude = 0.0 # 0.0 to 1.0 incoming
        self._disp_amp = 0.0 # Smoothed amplitude

        # Ribbon dynamics
        self._num_ribbons = 6
        self._points_per_ribbon = 24
        self._phase = 0.0

        # Color palette (Light mode primary)
        self._base_color = QColor("#18181B")
        self._accent_color = QColor("#0284c7")

        # Start render pulse
        self._timer = QTimer(self)
        self._timer.timeout.connect(self.update_animation)
        self._timer.start(16)  # ~60 fps

    def set_state(self, mode: str, amplitude: float = 0.0):
        self.mode = mode
        self.amplitude = amplitude

    def set_colors(self, base_hex: str, accent_hex: str):
        self._base_color = QColor(base_hex)
        self._accent_color = QColor(accent_hex)

    def update_animation(self):
        # State-driven physics
        target_amp = 0.0
        speed = 1.0

        if self.mode == "IDLE":
            target_amp = 0.05
            speed = 0.5
        elif self.mode == "LISTENING":
            target_amp = 0.15 + (self.amplitude * 0.4)
            speed = 1.5 + (self.amplitude * 2.0)
        elif self.mode == "THINKING":
            target_amp = 0.25
            speed = 0.8
        elif self.mode == "SPEAKING":
            target_amp = 0.3 + (self.amplitude * 0.7)
            speed = 2.5 + (self.amplitude * 3.0)
        elif self.mode == "ERROR":
            target_amp = 0.02
            speed = 0.2

        # Smooth interpolation
        self._disp_amp += (target_amp - self._disp_amp) * 0.15
        self._phase += 0.03 * speed

        self.update() # trigger paint event

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        cy = h / 2.0

        if w <= 0 or h <= 0:
            return

