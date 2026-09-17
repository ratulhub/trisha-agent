import unittest
import asyncio
import tempfile
import shutil
from pathlib import Path
from core.task_graph import (
    TaskGraph, TaskNode, NodeType, NodeStatus, TaskGraphExecutor,
    create_simple_graph, create_parallel_graph
)


class DummyHandlers:
    @staticmethod
    def success_action(params: dict, context: dict) -> str:
        return f"Success: {params.get('value')}"

    @staticmethod
    def fail_action(params: dict, context: dict) -> str:
        raise ValueError(f"Failed: {params.get('value')}")

    @staticmethod
    def slow_action(params: dict, context: dict) -> str:
        import time
        time.sleep(0.5)
        return "Slow action complete"


class TestTaskGraph(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.executor = TaskGraphExecutor(persistence_dir=Path(self.test_dir))
        self.executor.register_handler('success', DummyHandlers.success_action)
        self.executor.register_handler('fail', DummyHandlers.fail_action)
        self.executor.register_handler('slow', DummyHandlers.slow_action)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_simple_sequential_graph(self):
        steps = [
            {'action': 'success', 'parameters': {'value': '1'}},
            {'action': 'success', 'parameters': {'value': '2'}}
        ]
        graph = create_simple_graph("Test Sequential", steps)

