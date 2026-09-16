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

