"""
premium_ui/brand_config.py
Centralized Trisha Brand Configuration — Owner, Creator, Tagline, Version, Accent.
Never duplicate these strings elsewhere.
"""
from pathlib import Path
import json


class BrandConfig:
    """Centralized brand identity — configurable via config/api_keys.json or direct edit."""

    # Default values (immutable unless explicitly changed by owner)
    DEFAULTS = {
        "TRISHA_NAME": "TRISHA",
        "TRISHA_TAGLINE": "Personal Computer Agent",
        "CREATOR_NAME": "MD Abdur Rahim Ratul",
        "OWNER_NAME": "MD Abdur Rahim Ratul",
        "APP_VERSION": "TRISHA AI",
        "APP_PROTOCOL": "PREMIUM",
        "SUPPORT_TEXT": "Created by MD Abdur Rahim Ratul",
        "BRAND_SITE": "https://github.com/ratulhub/trisha-agent",
        "BRAND_COLOR": "#1d4ed8",
        "BRAND_DARK": "#18181B",
        "BRAND_LIGHT": "#FBFBFB",
        "BRAND_ACCENT": "#0284c7",
    }

    def __init__(self, config_path: Path = None):
        # Load from api_keys.json if available; else use defaults
        self.config_path = config_path or Path(__file__).resolve().parent.parent / "config" / "api_keys.json"
        self._data = self.DEFAULTS.copy()
        self._load_from_file()

