"""
core/screen_understanding.py
Universal Screen Perception with Accessibility Tree, UI Automation,
DOM Parsing, Visual Grounding, and Structured Representation.
Implements Sections 13 (Screen Understanding), 14 (Visual Recovery),
and 55 (Semantic Targeting).
"""
from __future__ import annotations
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, field
import time


@dataclass
class UIElement:
    """Structured representation of a UI control or text region."""
    id: Optional[str] = None
    type: str = "unknown"  # button, text, link, input, checkbox, etc.
    text: Optional[str] = None
    role: Optional[str] = None
    bounds: Dict[str, int] = field(default_factory=lambda: {"x": 0, "y": 0, "w": 0, "h": 0})
    parent_id: Optional[str] = None
    is_visible: bool = True
    confidence: float = 0.8
    source: str = "accessibility"  # accessibility, dom, visual, ocr


@dataclass
class WindowState:
    """Per-window structural perception state."""
    window_id: str
    title: str
    app_name: str
    is_active: bool
    elements: List[UIElement] = field(default_factory=list)
    screenshot_path: Optional[str] = None
    access_tree_available: bool = False


@dataclass
class ScreenPerception:
    """Complete screen perception output."""
    timestamp: float
    windows: List[WindowState]
    active_window_id: Optional[str] = None
    screen_bounds: Dict[str, int] = field(default_factory=lambda: {"w": 1920, "h": 1080})
    source_priority: List[str] = field(default_factory=lambda: ["accessibility", "dom", "visual", "ocr"])


class ScreenPerceptionEngine:
    """Layered perception engine. Tries accessibility first, falls back
    through DOM, visual parsing, and coordinate-based interaction."""

