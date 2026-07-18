import os
import glob
import sys
from typing import Dict, Any, List
from computer import get_computer_provider
from computer.core.filesystem import FileNode

def format_nodes(nodes: List[FileNode], max_results: int = 50) -> str:
    if not nodes:
        return "No files found."

    lines = [f"Found {len(nodes)} matches (showing up to {max_results}):"]
    for n in nodes[:max_results]:
        type_str = "DIR " if n.is_dir else "FILE"
        size_kb = n.size_bytes / 1024
        lines.append(f"- [{type_str}] `{n.path}` ({size_kb:.1f} KB)")

    if len(nodes) > max_results:
        lines.append(f"... and {len(nodes) - max_results} more.")
    return "\n".join(lines)

def search_everything_router(query: str, root_dir: str = None) -> str:
    """
    Section 56: SEARCH EVERYTHING - Multi-source global search engine router across
    Filesystem, Installed Apps, Running Processes, Clipboard, Downloads, and Documents.
    """
    provider = get_computer_provider()
    query_lower = query.lower().strip()
    results_blocks = [f"## Global Search Results for '{query}'\n"]

    # 1. Search Clipboard
    try:
        clip_text = provider.get_clipboard()
        if clip_text and query_lower in clip_text.lower():
            results_blocks.append(f"### Clipboard Match\n- Text: `{clip_text[:200]}`\n")
    except Exception:
        pass

