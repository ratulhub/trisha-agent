"""
premium_ui/main_window.py
Premium Trisha Desktop Interface.
Sidebar navigation, clean command composer, and high-end typography.
Implements Sections 6, 7, 8, 9, 22, 29, 39 of the TRISHA Specification.
"""
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QPushButton, QLineEdit, QScrollArea, QFrame,
    QSizePolicy, QStackedWidget
)
from PySide6.QtCore import Qt, QSize, QTimer
from PySide6.QtGui import QIcon, QFont, QColor, QDragEnterEvent, QDropEvent

from .brand_config import BRAND
from .audio_visualizer import FlowingVisualizer
from .task_visualizer import MissionCard


class Sidebar(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(200)
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {BRAND['BRAND_LIGHT']};
                border-right: 1px solid #e2e8f0;
            }}
            QPushButton {{
                text-align: left;
                padding: 10px 16px;
                border: none;
                border-radius: 6px;
                color: #475569;
                font-size: 14px;
                font-weight: 500;
                background: transparent;
            }}
            QPushButton:hover {{
                background-color: #f1f5f9;
                color: #0f172a;
            }}
            QPushButton:checked {{
                background-color: #e0e7ff;
                color: {BRAND['BRAND_COLOR']};
                font-weight: 600;
            }}
        """)

