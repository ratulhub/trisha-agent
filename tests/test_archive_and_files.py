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

        self.doc2 = os.path.join(self.test_dir, "doc2.txt")
        with open(self.doc2, "w", encoding="utf-8") as f:
            f.write("Content of document 2 - Trisha Archive Test")

        self.sub_dir = os.path.join(self.test_dir, "sub")
        os.makedirs(self.sub_dir, exist_ok=True)
        self.doc3 = os.path.join(self.sub_dir, "doc3.txt")
        with open(self.doc3, "w", encoding="utf-8") as f:
            f.write("Content of document 3 in subfolder")

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    def test_provider_archive_roundtrip(self):
        zip_path = os.path.join(self.test_dir, "bundle.zip")
        created = self.provider.compress_archive([self.doc1, self.sub_dir], zip_path)
        self.assertTrue(os.path.isfile(created))

