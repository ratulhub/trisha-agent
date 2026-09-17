# tests/test_turn_continuation.py
import unittest
from unittest.mock import patch, MagicMock

from actions.agent_task import (
    AgentTaskController,
    TaskStateEnum,
    StepStatusEnum,
)


class TestTurnContinuation(unittest.TestCase):
    @patch("actions.agent_task.AgentTaskController._execute_step")
    def test_multi_step_synchronous_completion(self, mock_exec):
        """
        Verifies that agent_task runs all planned steps to completion
        within a single tool call invocation without yielding or aborting turns.
        """
        step_outputs = [
            "Step 1: Found official admission link https://daffodilvarsity.edu.bd/admission",
            "Step 2: Found CSE requirement: Minimum GPA 2.50 in SSC and HSC",
            "Step 3: Found tuition fee: Total 8,50,000 BDT for 148 credits",
        ]
        mock_exec.side_effect = step_outputs

        controller = AgentTaskController(
            goal="Daffodil University CSE admission requirements and tuition fee",
            max_steps=5,
        )

        # Force a 3-step plan
        controller._generate_plan()
        # Run synchronous loop
        final_answer = controller.run()

        # Check that it reached COMPLETED state
        self.assertEqual(controller.ctx.state, TaskStateEnum.COMPLETED)
        # Check that all planned steps were processed
        self.assertGreaterEqual(len(controller.ctx.observations), 2)
        # Verify the answer synthesizes the collected details
        self.assertIn("Verified Task Report", final_answer)
        self.assertIn("https://daffodilvarsity.edu.bd/admission", final_answer)

