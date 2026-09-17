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

