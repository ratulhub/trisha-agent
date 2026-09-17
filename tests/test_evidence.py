# tests/test_evidence.py
import unittest
from actions.agent_task import EvidenceItem, TaskStep, AgentTaskController


class TestEvidence(unittest.TestCase):
    def test_evidence_item_creation(self):
        item = EvidenceItem(
            fact="Tuition fee is 8,50,000 BDT for 148 credits",
            source="https://daffodilvarsity.edu.bd/tuition",
            confidence=0.98,
        )
        self.assertEqual(item.confidence, 0.98)
        self.assertIn("daffodilvarsity.edu.bd", item.source)
        d = item.to_dict()
        self.assertEqual(d["fact"], item.fact)

    def test_evidence_extraction_from_observation(self):
        controller = AgentTaskController(goal="Test extraction")
        step = TaskStep(
            index=0,
            action="web_search",
            arguments={"url": "https://example.com/admission"},
        )
        obs = (
            "Official Admission Notice:\n"
            "• Minimum GPA 2.50 in SSC and HSC\n"
            "• Total Credits required: 148\n"
            "Source: https://example.com/admission"
        )
        controller._extract_evidence(step, obs)
        self.assertGreaterEqual(len(controller.ctx.evidence), 2)
        self.assertTrue(any("GPA 2.50" in e.fact for e in controller.ctx.evidence))
        self.assertTrue(any("148" in e.fact for e in controller.ctx.evidence))

