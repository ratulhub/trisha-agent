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

    def test_list_windows(self):
        windows = self.wm.list_windows()
        self.assertIsInstance(windows, list)
        if windows:
            first = windows[0]
            self.assertIsInstance(first, Window)
            self.assertTrue(bool(first.id))
            self.assertTrue(bool(first.title))
            self.assertIn("width", first.bounds)
            self.assertIn("height", first.bounds)

    def test_get_active_window(self):
        active = self.wm.get_active_window()
        if active is not None:
            self.assertIsInstance(active, Window)
            self.assertTrue(bool(active.id))
            self.assertTrue(active.is_active)

