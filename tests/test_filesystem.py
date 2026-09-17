import unittest
import os
import tempfile
import shutil
from computer.windows.filesystem import WindowsFileSystemProvider
from actions.filesystem_agent import filesystem_agent

class TestWindowsFileSystemProvider(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory structure for testing
        self.test_dir = tempfile.mkdtemp()

