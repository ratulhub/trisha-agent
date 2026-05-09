"""
core/agent_memory_tracker.py
Agent Self-Observation System maintaining separate PLAN, ACTION,
OBSERVATION, VERIFICATION fields. Implements Sections 46, 47, 48.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional, List, Any
from pathlib import Path
import json
from datetime import datetime


@dataclass
class PlanRecord:
    goal: str
    decomposed_subtasks: List[str]
    selected_strategy: str
    preconditions_checked: bool = False
    created_at: float = 0.0


@dataclass
class ActionRecord:
    action_name: str
    parameters: dict
    executed_at: float = 0.0
    completed_at: float = 0.0
    result_summary: Optional[str] = None


@dataclass
class ObservationRecord:
    action_id: str  # References ActionRecord
    real_state_after: str  # Description of actual machine/environment state
    verification_passed: bool = False
    errors_detected: List[str] = field(default_factory=list)
    observed_at: float = 0.0


@dataclass
class VerificationRecord:
    subtask_id: str
    expected_result: str
    actual_result: str
    verified: bool = False
    recovery_applied: bool = False
    verified_at: float = 0.0

