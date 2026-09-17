import unittest
import sys
from pathlib import Path
from actions.terminal_agent import terminal_agent

class TestTerminalAgent(unittest.TestCase):
    def test_run_command_echo(self):
        res = terminal_agent({"action": "run_command", "command": "echo Hello Trisha Terminal"})
        self.assertIn("Status: SUCCESS", res)
        self.assertIn("Hello Trisha Terminal", res)

