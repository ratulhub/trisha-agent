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


def _gemini_search(query: str) -> str:
    if _is_gemini_quota_exhausted():
        results = _ddg_search(query)
        return _format_ddg(query, results)

    # Silence AFC warning from google-genai
    try:
        from google.genai.models import Models
        Models._logged_afc_warning = True
    except Exception:
        pass

    from google import genai

    try:
        client   = genai.Client(api_key=_get_api_key(), http_options={"timeout": 12000})
        response = client.models.generate_content(
            model="models/gemini-3.5-flash-lite",
            contents=query,
            config={"tools": [{"google_search": {}}]},
        )

        text = ""
        for part in response.candidates[0].content.parts:
            if hasattr(part, "text") and part.text:
                text += part.text

        text = text.strip()
        if not text:
            raise ValueError("Gemini returned an empty response.")
        return text
    except Exception as e:
        err_str = str(e)
        if "429" in err_str or "RESOURCE_EXHAUSTED" in err_str:
            _mark_gemini_quota_exhausted()
            print("[WebSearch] 🌐 Google Search Grounding quota reached (429) — smoothly using DuckDuckGo search.")
        else:
            print(f"[WebSearch] ⚠️ Gemini search note: {e}")
        results = _ddg_search(query)
        return _format_ddg(query, results)


def _ddg_search(query: str, max_results: int = 6) -> list[dict]:
    try:
        from ddgs import DDGS
    except ImportError:
        from duckduckgo_search import DDGS

