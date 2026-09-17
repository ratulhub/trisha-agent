# tests/test_greeting.py
import re
import unittest
from pathlib import Path


class GreetingHelper:
    """Helper implementing Trisha's Cultural Greeting Protocol."""

    def __init__(self, user_name: str = "Ratul"):
        self.user_name = user_name
        self.greeted = False

