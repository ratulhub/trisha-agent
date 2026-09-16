# actions/system_discovery.py
from typing import Dict, Any, Optional
import platform
import subprocess

from computer import get_computer_provider

def system_discovery(parameters: dict = None, player=None) -> str:
    """
    Discovers the system's specs, screens, installed applications, and running processes.
    Returns a rich markdown summary of the environment.
    """
    params = parameters or {}
    include_apps = params.get("include_apps", True)
    include_processes = params.get("include_processes", False)
    check_cli_tools = params.get("check_cli_tools", False)

    if player:
        player.write_log("[System Discovery] Scanning environment...")

    provider = get_computer_provider()
    
    # 1. System Info
    sys_info = provider.get_system_info()
    
    # 2. Screens
    screens = provider.get_screens()
    
    markdown_lines = [
        f"## System Discovery Manifest",
        f"**OS:** {sys_info.os_name} {sys_info.os_version}",
        f"**Architecture:** {sys_info.architecture}",
        f"**CPU Cores:** {sys_info.cpu_cores}",
        f"**Total Memory:** {sys_info.total_memory_mb / 1024:.2f} GB",
        f"**Hostname:** {sys_info.hostname}",
        "",
        "### Screens",
    ]
    
