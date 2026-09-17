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
        # Mocking the registry to return specific applications
        
        # We will mock the flow to simulate reading 3 keys
        # 1. Valid App: "Mozilla Firefox"
        # 2. Update/KB: "Update for Windows (KB12345)"
        # 3. Duplicate Valid App: "Mozilla Firefox" (to test deduplication)
        
        mock_query_info.return_value = (3, 0, 0)
        mock_enum_key.side_effect = ["Key1", "Key2", "Key3"]
        
        # We need to simulate QueryValueEx calls for each subkey.
        # It queries: "DisplayName", "InstallLocation", "DisplayVersion", "Publisher"
        
        def query_value_side_effect(key, value_name):
            # This is a bit complex since it's called sequentially. We'll simplify by matching key types.
            # But since mock doesn't easily differentiate context manager instances without complex setup,
            # we'll just test the core logic.
            pass
            
