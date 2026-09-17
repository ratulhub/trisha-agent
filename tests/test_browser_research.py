# tests/test_browser_research.py
import unittest
from unittest.mock import patch, MagicMock

from actions.browser_control import (
    _clean_html_to_sections,
    extract_info_page,
    research_site_crawl,
    browser_control,
)


