import unittest
import platform
from computer.core.models import Window, Screen
from computer.windows.window_manager import WindowsWindowManager
from computer.windows.ui_automation import WindowsUIAutomation
from actions.computer_control import computer_control

class TestWindowsWindowManager(unittest.TestCase):
    def setUp(self):
        if platform.system() != "Windows":
            self.skipTest("Requires Windows")
        self.wm = WindowsWindowManager()

