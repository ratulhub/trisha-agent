import subprocess
import sys
import json
import re
import time
from pathlib import Path


def get_base_dir():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


BASE_DIR         = get_base_dir()
API_CONFIG_PATH  = BASE_DIR / "config" / "api_keys.json"
PROJECTS_DIR     = Path.home() / "Desktop" / "TrishaProjects"
MAX_FIX_ATTEMPTS = 5
MODEL_PLANNER    = "models/gemini-3.5-flash-lite"
MODEL_WRITER     = "models/gemini-3.5-flash-lite"

def _get_api_key() -> str:
    with open(API_CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)["gemini_api_key"]


def _get_model(model_name: str):
    from google import genai
    _c = genai.Client(api_key=_get_api_key(), http_options={"timeout": 12000})

    class _W:
        def generate_content(self, contents):
            return _c.models.generate_content(model=model_name, contents=contents)

    return _W()

