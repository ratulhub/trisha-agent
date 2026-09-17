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
