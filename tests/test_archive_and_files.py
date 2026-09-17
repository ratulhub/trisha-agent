import unittest
import os
import tempfile
import shutil
from actions.filesystem_agent import filesystem_agent
from computer.windows.filesystem import WindowsFileSystemProvider

class TestArchiveAndFiles(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.provider = WindowsFileSystemProvider()

        # Create sample files
        self.doc1 = os.path.join(self.test_dir, "doc1.txt")
        with open(self.doc1, "w", encoding="utf-8") as f:
            f.write("Content of document 1 - Trisha Archive Test")

