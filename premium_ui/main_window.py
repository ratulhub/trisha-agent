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

