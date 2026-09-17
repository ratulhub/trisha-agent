# tests/test_web_research.py
import unittest
from unittest.mock import patch, MagicMock

from actions.web_search import (
    _rank_and_enrich_results,
    _scrape_page_content,
    _format_ddg,
    _search,
    _research,
    web_search,
)

