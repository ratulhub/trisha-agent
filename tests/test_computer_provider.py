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

