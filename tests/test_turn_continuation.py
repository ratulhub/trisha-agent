# tests/test_turn_continuation.py
import unittest
from unittest.mock import patch, MagicMock

from actions.agent_task import (
    AgentTaskController,
    TaskStateEnum,
    StepStatusEnum,
)

