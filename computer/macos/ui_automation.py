import subprocess
from ..core.exceptions import UIAutomationError

class MacOSUIAutomation:
    """macOS UI Automation using pyautogui, pyperclip, and AppleScript (osascript)."""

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

    def click(self, x: int = None, y: int = None, button: str = "left", double: bool = False):
        if self.pyautogui:
            try:
                clicks = 2 if double else 1
                if x is not None and y is not None:
                    self.pyautogui.click(x=x, y=y, button=button, clicks=clicks)
                else:
                    self.pyautogui.click(button=button, clicks=clicks)
                return
            except Exception as e:
                raise UIAutomationError(f"Click failed: {e}")

        # AppleScript fallback for clicking
        if x is not None and y is not None:
            script = f'tell application "System Events" to click at {{{x}, {y}}}'
            try:
                subprocess.run(["osascript", "-e", script], check=True)
                return
            except Exception as e:
                raise UIAutomationError(f"osascript click failed: {e}")

