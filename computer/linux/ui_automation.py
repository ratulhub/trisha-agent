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

        if self.xdotool:
            btn_num = "1" if button == "left" else ("3" if button == "right" else "2")
            try:
                if x is not None and y is not None:
                    subprocess.run([self.xdotool, "mousemove", str(x), str(y)], check=True)
                repeat = ["--repeat", "2", "--delay", "50"] if double else []
                subprocess.run([self.xdotool, "click"] + repeat + [btn_num], check=True)
                return
            except Exception as e:
                raise UIAutomationError(f"xdotool click failed: {e}")

        raise UIAutomationError("Neither pyautogui nor xdotool is available for click")

    def move(self, x: int, y: int, duration: float = 0.2):
        if self.pyautogui:
            try:
                self.pyautogui.moveTo(x=x, y=y, duration=duration)
                return
            except Exception:
                pass

        if self.xdotool:
            subprocess.run([self.xdotool, "mousemove", str(x), str(y)])
            return

        raise UIAutomationError("Mouse move unavailable")

    def drag(self, x1: int, y1: int, x2: int, y2: int, duration: float = 0.5):
        if self.pyautogui:
            try:
                self.pyautogui.moveTo(x1, y1, duration=0.2)
                self.pyautogui.dragTo(x2, y2, duration=duration, button="left")
                return
            except Exception:
                pass
        raise UIAutomationError("Mouse drag unavailable")

    def scroll(self, direction: str = "down", amount: int = 3):
        if self.pyautogui:
            try:
                clicks = amount if direction in ("up", "right") else -amount
                if direction in ("up", "down"):
                    self.pyautogui.scroll(clicks)
                else:
                    self.pyautogui.hscroll(clicks)
                return
            except Exception:
                pass
        raise UIAutomationError("Scroll unavailable")

    def type_text(self, text: str, delay: float = 0.0):
        if self.pyautogui:
            try:
                self.pyautogui.write(text, interval=delay)
                return
            except Exception:
                pass

        if self.xdotool:
            subprocess.run([self.xdotool, "type", "--delay", str(int(delay*1000)), text])
            return

        raise UIAutomationError("Type text unavailable")

    def press_key(self, key: str):
        if self.pyautogui:
            try:
                self.pyautogui.press(key)
                return
            except Exception:
                pass

        if self.xdotool:
            subprocess.run([self.xdotool, "key", key])
            return

        raise UIAutomationError("Press key unavailable")

    def hotkey(self, *keys: str):
        if self.pyautogui:
            try:
                self.pyautogui.hotkey(*keys)
                return
            except Exception:
                pass

