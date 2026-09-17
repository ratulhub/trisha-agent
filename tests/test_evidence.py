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

