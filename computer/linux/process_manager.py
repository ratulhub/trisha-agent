import platform
import subprocess
from typing import List, Optional
from ..core.models import Process, SystemInfo

class LinuxProcessManager:
    """Process management for Linux systems using psutil and native utilities."""

    def __init__(self):
        try:
            import psutil
            self.psutil = psutil
        except ImportError:
            self.psutil = None

    def list_processes(self) -> List[Process]:
        if not self.psutil:
            return []

        processes = []
        for p in self.psutil.process_iter(['pid', 'name', 'exe', 'cpu_percent', 'memory_info']):
            try:
                info = p.info
                mem_mb = info['memory_info'].rss / (1024 * 1024) if info.get('memory_info') else 0.0
                processes.append(Process(
                    pid=info['pid'],
                    name=info['name'] or "",
                    executable=info['exe'],
                    cpu_percent=info['cpu_percent'] or 0.0,
                    memory_mb=mem_mb
                ))
            except (self.psutil.NoSuchProcess, self.psutil.AccessDenied, self.psutil.ZombieProcess):
                pass
        return processes

    def get_system_info(self) -> SystemInfo:
        os_name = "Linux"
        os_version = platform.release()
        architecture = platform.machine()
        hostname = platform.node()

        cpu_cores = 0
        total_memory_mb = 0.0

