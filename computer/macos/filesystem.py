import os
import subprocess
import shutil
from typing import List, Optional
from ..core.filesystem import BaseFileSystemProvider, FileNode

class MacOSFileSystemProvider(BaseFileSystemProvider):
    """macOS-specific FileSystemProvider using Spotlight (mdfind), fd, and ripgrep."""

    def _native_search_by_name(self, directory: str, pattern: str, recursive: bool = True) -> Optional[List[FileNode]]:
        mdfind_path = shutil.which("mdfind")
        if mdfind_path:
            try:
                # mdfind -onlyin directory -name pattern
                cmd = [mdfind_path, "-onlyin", directory, "-name", pattern]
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
        return None

