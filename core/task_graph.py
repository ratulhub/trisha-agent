"""
core/task_graph.py
Dynamic Task Graph Engine with Parallel Execution, Dependencies, and Persistence.
Implements Sections 6, 36, 37, 39, 48 of the TRISHA specification.
"""
from __future__ import annotations
import asyncio
import json
import time
import hashlib
from dataclasses import dataclass, field, asdict
from enum import Enum, auto
from pathlib import Path
from typing import Optional, List, Dict, Set, Any, Callable
import threading


class NodeStatus(str, Enum):
    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class NodeType(str, Enum):
    ACTION = "action"
    CONDITION = "condition"
    PARALLEL = "parallel"
    SEQUENCE = "sequence"

