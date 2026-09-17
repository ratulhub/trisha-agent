import unittest
from unittest.mock import patch
from computer import get_computer_provider
from computer.windows.provider import WindowsProvider
from computer.macos.provider import MacOSProvider
from computer.linux.provider import LinuxProvider

class TestComputerProvider(unittest.TestCase):
    def setUp(self):
        # Reset the singleton for each test
        import computer
        computer._provider_instance = None

    @patch('platform.system')
    def test_get_computer_provider_windows(self, mock_system):
        mock_system.return_value = 'Windows'
        provider = get_computer_provider()
        self.assertIsInstance(provider, WindowsProvider)

    @patch('platform.system')
    def test_get_computer_provider_macos(self, mock_system):
        mock_system.return_value = 'Darwin'
        provider = get_computer_provider()
        self.assertIsInstance(provider, MacOSProvider)
        self.assertIsNotNone(provider.filesystem)
        self.assertIsNotNone(provider.capabilities)

    @patch('platform.system')
    def test_get_computer_provider_linux(self, mock_system):
        mock_system.return_value = 'Linux'
        provider = get_computer_provider()
        self.assertIsInstance(provider, LinuxProvider)
        self.assertIsNotNone(provider.filesystem)
        self.assertIsNotNone(provider.capabilities)

