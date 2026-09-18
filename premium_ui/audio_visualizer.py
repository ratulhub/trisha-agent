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

