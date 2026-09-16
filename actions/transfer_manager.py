"""
actions/transfer_manager.py
Download / Upload / File Transfer Management Agent
Implements Section 22 of the TRISHA Specification.
"""
import os
import shutil
import time
from pathlib import Path
from typing import Optional

def transfer_manager(parameters: dict = None, player=None) -> str:
    """Manage downloads, wait for completion, organize files, and handle uploads."""
    params = parameters or {}
    action = params.get("action", "").lower()

    if not action:
        return "Error: 'action' parameter required (wait_download, organize, verify)."

    downloads_dir = Path.home() / "Downloads"

    if action == "wait_download":
        filename = params.get("filename", "")
        timeout = params.get("timeout", 60) # seconds

        if not filename:
            # Wait for ANY new download to finish
            return _wait_for_any_download(downloads_dir, timeout)
        else:
            return _wait_for_specific_download(downloads_dir, filename, timeout)

    elif action == "organize":
        return _organize_downloads(downloads_dir)

    elif action == "verify":
        filename = params.get("filename", "")
        if not filename:
             return "Error: 'filename' required for verify action."
        path = downloads_dir / filename
        if path.exists() and not path.name.endswith(".crdownload") and not path.name.endswith(".part"):
             size_mb = path.stat().st_size / (1024 * 1024)
             return f"Verified: {filename} exists. Size: {size_mb:.2f} MB."
        return f"File {filename} not found or still downloading."

