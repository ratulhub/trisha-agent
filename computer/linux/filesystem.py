import os
import subprocess
import shutil
from typing import List, Optional
from ..core.filesystem import BaseFileSystemProvider, FileNode

class LinuxFileSystemProvider(BaseFileSystemProvider):
    """Linux-specific FileSystemProvider with locate/plocate, fd, and ripgrep integration."""

    def _native_search_by_name(self, directory: str, pattern: str, recursive: bool = True) -> Optional[List[FileNode]]:
        # Try fd or locate
        fd_path = shutil.which("fd") or shutil.which("fdfind")
        if fd_path:
            try:
                cmd = [fd_path, "--glob", pattern, directory]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
                if result.returncode == 0 and result.stdout.strip():
                    file_paths = result.stdout.strip().splitlines()
                    results = []
                    for fp in file_paths:
                        fp = fp.strip()
                        if os.path.exists(fp):
                            try:
                                stat = os.stat(fp)
                                results.append(FileNode(
                                    path=os.path.abspath(fp),
                                    name=os.path.basename(fp),
                                    is_dir=os.path.isdir(fp),
                                    size_bytes=stat.st_size,
                                    created_at=getattr(stat, 'st_ctime', stat.st_mtime),
                                    modified_at=stat.st_mtime,
                                    extension=os.path.splitext(fp)[1].lower() if not os.path.isdir(fp) else ""
                                ))
                            except Exception:
                                continue
                    return results
            except Exception:
                pass

        # Fallback to locate/plocate
        locate_path = shutil.which("plocate") or shutil.which("locate")
        if locate_path:
            try:
                cmd = [locate_path, "-i", "-b", pattern]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
                if result.returncode == 0 and result.stdout.strip():
                    dir_abs = os.path.abspath(directory)
                    file_paths = [fp for fp in result.stdout.strip().splitlines() if fp.startswith(dir_abs)]
                    results = []
                    for fp in file_paths:
                        fp = fp.strip()
                        if os.path.exists(fp):
