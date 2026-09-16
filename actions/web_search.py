#web_search.py
import json
import re
import sys
import urllib.parse
from pathlib import Path

import requests
from bs4 import BeautifulSoup

def _get_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


BASE_DIR        = _get_base_dir()
API_CONFIG_PATH = BASE_DIR / "config" / "api_keys.json"


def _get_api_key() -> str:
    with open(API_CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)["gemini_api_key"]


import time

_gemini_quota_exhausted_until = 0.0

def _is_gemini_quota_exhausted() -> bool:
    global _gemini_quota_exhausted_until
    return time.time() < _gemini_quota_exhausted_until

def _mark_gemini_quota_exhausted():
    global _gemini_quota_exhausted_until
    _gemini_quota_exhausted_until = time.time() + 900.0  # 15 minutes cooldown


