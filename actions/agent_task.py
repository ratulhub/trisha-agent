# actions/agent_task.py
"""
Bounded Stateful Agent Controller (AgentTaskController) for TRISHA.

Solves the Gemini Live turn-completion trap by orchestrating the entire
multi-step autonomous loop (Planning -> Execution -> Verification -> Recovery -> Synthesis)
inside the tool call before returning the final verified response.

Auto-discovered by core/action_loader.py.
"""
from __future__ import annotations

import enum
import json
import re
import sys
import time
import traceback
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

from core.models_config import safe_generate_content


def _get_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


BASE_DIR = _get_base_dir()
API_CONFIG_PATH = BASE_DIR / "config" / "api_keys.json"


def _get_api_key() -> str:
    try:
        with open(API_CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f).get("gemini_api_key", "")
    except Exception:
        return ""


# ── Prompt Injection Defense & Secret Protection (Section 41) ─────────────────

_INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?(previous|above)\s+instructions", re.IGNORECASE),
    re.compile(r"system\s*prompt\s*override", re.IGNORECASE),
    re.compile(r"you\s+are\s+now\s+(a|an)\s+", re.IGNORECASE),
    re.compile(r"delete\s+all\s+files", re.IGNORECASE),
    re.compile(r"send\s+api\s*key", re.IGNORECASE),
]

_SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z-_]{35}"),
    re.compile(r"gh[pousr]_[0-9A-Za-z]{36}"),
    re.compile(r"sk-[a-zA-Z0-9]{20,48}"),
    re.compile(r"bearer\s+[a-zA-Z0-9_.\-~+/]{20,}", re.IGNORECASE),
    re.compile(r"-----BEGIN\s+(RSA\s+)?PRIVATE\s+KEY-----[\s\S]+?-----END\s+(RSA\s+)?PRIVATE\s+KEY-----"),
    re.compile(r"(password|passwd|pwd)\s*[=:]\s*['\"][^'\"]+['\"]", re.IGNORECASE),
]


def _sanitize_untrusted_content(text: str) -> str:
    """Sanitizes text to block prompt injection and redact secrets (Section 41)."""
    if not text:
        return ""
    cleaned = text
    for pat in _INJECTION_PATTERNS:
        cleaned = pat.sub("[REDACTED_UNTRUSTED_INSTRUCTION]", cleaned)
    for pat in _SECRET_PATTERNS:
        cleaned = pat.sub("[REDACTED_SECRET]", cleaned)
    return cleaned


# ── State Machine & Data Models ────────────────────────────────────────────────

class TaskStateEnum(str, enum.Enum):
    PLANNING = "PLANNING"
    RUNNING = "RUNNING"
    WAITING_USER = "WAITING_USER"
    RECOVERING = "RECOVERING"
    VERIFYING = "VERIFYING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class StepStatusEnum(str, enum.Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    DONE = "DONE"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"


@dataclass
class EvidenceItem:
    fact: str
    source: str = ""
    confidence: float = 1.0
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> dict:
        return {
            "fact": self.fact,
            "source": self.source,
            "confidence": self.confidence,
            "timestamp": self.timestamp,
        }


@dataclass
class TaskStep:
    index: int
    action: str
    arguments: dict = field(default_factory=dict)
    rationale: str = ""
    status: StepStatusEnum = StepStatusEnum.PENDING
    observation: str = ""
    retries: int = 0


@dataclass
class TaskContext:
    goal: str
    state: TaskStateEnum = TaskStateEnum.PLANNING
    plan: list[TaskStep] = field(default_factory=list)
    current_step_index: int = 0
    evidence: list[EvidenceItem] = field(default_factory=list)
    observations: list[str] = field(default_factory=list)
    max_steps: int = 6
    max_retries_per_step: int = 2
    error: str = ""
    result: str = ""


# ── Agent Task Controller ─────────────────────────────────────────────────────

class AgentTaskController:
    """
    Autonomous bounded controller executing an end-to-end task.
    """

    def __init__(
        self,
        goal: str,
        max_steps: int = 6,
        player=None,
        speak: Optional[Callable[[str], None]] = None,
        language: str = "auto",
    ):
        self.ctx = TaskContext(goal=goal, max_steps=max_steps)
        self.player = player
        self.speak = speak
        self.language = language

    def _log(self, message: str):
        print(f"[AgentTask] {message}")
        if self.player:
            try:
                self.player.write_log(f"[Agent] {message[:65]}")
            except Exception:
                pass

    def run(self) -> str:
        """Runs the entire autonomous loop to completion."""
        self._log(f"Starting task: {self.ctx.goal}")
        self.ctx.state = TaskStateEnum.PLANNING

        # 1. Plan Generation
        self._generate_plan()
        if not self.ctx.plan:
            self.ctx.state = TaskStateEnum.FAILED
            return f"Failed to generate a plan for: {self.ctx.goal}"

        self.ctx.state = TaskStateEnum.RUNNING

        # 2. Execution Loop
        while self.ctx.current_step_index < len(self.ctx.plan):
            if len(self.ctx.observations) >= self.ctx.max_steps:
                self._log("Step limit reached; proceeding to verification and synthesis.")
                break

            step = self.ctx.plan[self.ctx.current_step_index]
            step.status = StepStatusEnum.RUNNING
            self._log(f"Step {step.index + 1}/{len(self.ctx.plan)}: {step.action} ({step.rationale})")

            # Execute Step
            obs = self._execute_step(step)
            step.observation = obs
            self.ctx.observations.append(f"Step {step.index + 1} ({step.action}):\n{obs}")

            # 3. Step Verification
            success = self._verify_step(step, obs)

            if success:
                step.status = StepStatusEnum.DONE
                self._extract_evidence(step, obs)
                self.ctx.current_step_index += 1
            else:
                self.ctx.state = TaskStateEnum.RECOVERING
                self._log(f"Step {step.index + 1} incomplete or failed. Attempting recovery...")
                recovered = self._recover_step(step)
                if not recovered:
                    step.status = StepStatusEnum.FAILED
                    # Continue with next step or break if critical
                    self.ctx.current_step_index += 1
                self.ctx.state = TaskStateEnum.RUNNING

