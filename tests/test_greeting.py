# tests/test_greeting.py
import re
import unittest
from pathlib import Path


class GreetingHelper:
    """Helper implementing Trisha's Cultural Greeting Protocol."""

    def __init__(self, user_name: str = "Ratul"):
        self.user_name = user_name
        self.greeted = False

    def select_greeting(self, user_message: str, force_greeting: bool = False) -> str:
        # Anti-repetition rule: do not repeat if already greeted, unless forced
        if self.greeted and not force_greeting:
            return ""

        # Language / cultural context detection
        # Check for Bengali characters (\u0980-\u09FF) or Muslim-majority phrases
        is_bangla = bool(re.search(r"[\u0980-\u09FF]", user_message))
        is_islamic = any(w in user_message.lower() for w in ("salam", "assalam", "alaikum", "কেমন", "সালাম"))

        if is_bangla or is_islamic:
            greeting = "আসসালামু আলাইকুম"
        else:
            greeting = f"Hello dear, {self.user_name}"

        self.greeted = True
        return greeting


class TestGreetingProtocol(unittest.TestCase):
    def test_prompt_txt_contains_greeting_protocol(self):
        prompt_path = Path(__file__).resolve().parent.parent / "core" / "prompt.txt"
        self.assertTrue(prompt_path.exists())
        content = prompt_path.read_text(encoding="utf-8")
        self.assertIn("CULTURAL GREETING PROTOCOL", content)
        self.assertIn("Assalamu Alaikum", content)
        self.assertIn("আসসালামু আলাইকুম", content)
        self.assertIn("Hello dear, Ratul", content)
        self.assertIn("Anti-Repetition Rule", content)

    def test_prompt_txt_contains_anti_laziness_mandate(self):
        prompt_path = Path(__file__).resolve().parent.parent / "core" / "prompt.txt"
        content = prompt_path.read_text(encoding="utf-8")
        self.assertIn("ANTI-LAZINESS & FULL TASK COMPLETION MANDATE", content)
        self.assertIn("আমি বের করে দিচ্ছি", content)

