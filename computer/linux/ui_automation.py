import subprocess
import shutil
import time
from ..core.exceptions import UIAutomationError

class LinuxUIAutomation:
    """Linux UI automation using pyautogui, pyperclip, and xdotool."""

    def __init__(self):
        try:
            import pyautogui
            self.pyautogui = pyautogui
            self.pyautogui.FAILSAFE = True
            self.pyautogui.PAUSE = 0.05
        except ImportError:
            self.pyautogui = None

        try:
            import pyperclip
            self.pyperclip = pyperclip
        except ImportError:
            self.pyperclip = None

        self.xdotool = shutil.which("xdotool")

    def click(self, x: int = None, y: int = None, button: str = "left", double: bool = False):
        if self.pyautogui:
            try:
                clicks = 2 if double else 1
                if x is not None and y is not None:
                    self.pyautogui.click(x=x, y=y, button=button, clicks=clicks)
                else:
                    self.pyautogui.click(button=button, clicks=clicks)
                return
            except Exception:
                pass

