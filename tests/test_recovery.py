# tests/test_recovery.py
import unittest
from unittest.mock import patch, MagicMock

from actions.agent_task import (
    AgentTaskController,
    TaskStep,
    StepStatusEnum,
    TaskStateEnum,
)


class TestRecovery(unittest.TestCase):
    @patch("actions.web_search.web_search")
    def test_browser_control_failure_recovers_via_web_search(self, mock_web_search):
        mock_web_search.return_value = (
            "Recovered Search Results:\n"
            "• Found admission requirements: GPA 2.50 in SSC and HSC\n"
            "Source: https://daffodilvarsity.edu.bd/recovered"
        )
        controller = AgentTaskController(goal="Find Daffodil CSE admission")
        step = TaskStep(
            index=0,
            action="browser_control",
            arguments={"action": "research_site", "url": "https://invalid-site-broken.edu.bd"},
            rationale="Crawl site",
        )

