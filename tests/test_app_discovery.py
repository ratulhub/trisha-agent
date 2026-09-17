import unittest
from unittest.mock import patch, MagicMock
from computer.core.models import Application
from computer.windows.app_discovery import WindowsAppDiscovery

class TestWindowsAppDiscovery(unittest.TestCase):
    
    @patch('winreg.OpenKey')
    @patch('winreg.QueryInfoKey')
    @patch('winreg.EnumKey')
    @patch('winreg.QueryValueEx')
    def test_list_applications_deduplication_and_filtering(self, mock_query_value, mock_enum_key, mock_query_info, mock_open_key):
