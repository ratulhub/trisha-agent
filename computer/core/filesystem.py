from dataclasses import dataclass
from typing import List, Optional, Dict, Any, Generator
from abc import ABC, abstractmethod
import os
import sys
import hashlib
import fnmatch
import time
import zipfile
import tarfile
import shutil
import xml.etree.ElementTree as ET


@dataclass
class FileNode:
    path: str
    name: str
    is_dir: bool
    size_bytes: int
    created_at: float
    modified_at: float
    extension: str


class FileSystemProvider(ABC):
    """Abstract Base Class for Filesystem Access."""

    @abstractmethod
    def search_by_name(self, directory: str, pattern: str, recursive: bool = True) -> List[FileNode]:
        pass

    @abstractmethod
    def search_by_metadata(
        self,
        directory: str,
        min_size: Optional[int] = None,
        max_size: Optional[int] = None,
        modified_after: Optional[float] = None,
        modified_before: Optional[float] = None
    ) -> List[FileNode]:
        pass

    @abstractmethod
    def search_content(self, directory: str, text_query: str, extensions: Optional[List[str]] = None) -> List[FileNode]:
        pass

    @abstractmethod
    def find_duplicates(self, directory: str, extensions: Optional[List[str]] = None) -> List[List[FileNode]]:
        pass

    @abstractmethod
    def compress_archive(self, sources: List[str], dest_archive: str, format: str = "zip") -> str:
        pass

    @abstractmethod
    def extract_archive(self, archive_path: str, dest_dir: str) -> str:
        pass

    @abstractmethod
    def inspect_archive(self, archive_path: str) -> List[dict]:
        pass

    @abstractmethod
    def read_text_file(self, file_path: str, max_chars: int = 50000) -> str:
        pass

    @abstractmethod
    def write_text_file(self, file_path: str, content: str, overwrite: bool = True) -> bool:
        pass

    @abstractmethod
    def delete_path(self, target_path: str) -> bool:
        pass


class BaseFileSystemProvider(FileSystemProvider):
    """Universal Base Implementation of FileSystemProvider with rich content extraction & fallbacks."""

    def _create_node(self, entry: os.DirEntry) -> FileNode:
        try:
            stat = entry.stat()
            size = stat.st_size
            ctime = getattr(stat, 'st_ctime', stat.st_mtime)
            mtime = stat.st_mtime
        except Exception:
            size, ctime, mtime = 0, 0.0, 0.0

