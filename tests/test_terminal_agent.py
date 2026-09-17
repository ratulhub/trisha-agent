import unittest
import sys
from pathlib import Path
from actions.terminal_agent import terminal_agent

class TestTerminalAgent(unittest.TestCase):
    def test_run_command_echo(self):
        res = terminal_agent({"action": "run_command", "command": "echo Hello Trisha Terminal"})
        self.assertIn("Status: SUCCESS", res)
        self.assertIn("Hello Trisha Terminal", res)

    def test_run_command_nonzero_exit(self):
        py_exe = sys.executable
        cmd = f'"{py_exe}" -c "import sys; sys.exit(7)"'
        res = terminal_agent({"action": "run_command", "command": cmd})
        self.assertIn("FAILED (exit code 7)", res)

    def test_timeout_handling(self):
        py_exe = sys.executable
        cmd = f'"{py_exe}" -c "import time; time.sleep(5)"'
        res = terminal_agent({"action": "run_command", "command": cmd, "timeout": 0.5})
        self.assertIn("TIMEOUT", res)

    def test_get_and_set_cwd(self):
        orig_res = terminal_agent({"action": "get_cwd"})
        self.assertIn("Current working directory:", orig_res)

        target = str(Path.home())
        cd_res = terminal_agent({"action": "set_cwd", "directory": target})
        self.assertIn(target, cd_res)

