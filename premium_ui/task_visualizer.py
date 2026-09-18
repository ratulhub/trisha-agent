"""
premium_ui/task_visualizer.py
Elegant Multi-step Task Timeline Visualization.
Replaces technical output with clean, user-friendly task graphs.
Implements Sections 10 and 11.
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QColor, QPainter, QPen

class TaskDot(QWidget):
    """Subtle marker for a step: Pending, Running, Success, Failed."""
