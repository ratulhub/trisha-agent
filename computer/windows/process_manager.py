from typing import List, Optional
from ..core.models import Process, SystemInfo
import platform

class WindowsProcessManager:
    def __init__(self):
        try:
            import psutil
            self.psutil = psutil
        except ImportError:
            self.psutil = None

    def list_processes(self) -> List[Process]:
        if not self.psutil:
            # Fallback or stub if psutil is not available
            return []
            
        processes = []
        for p in self.psutil.process_iter(['pid', 'name', 'exe', 'cpu_percent', 'memory_info']):
            try:
                info = p.info
                mem_mb = info['memory_info'].rss / (1024 * 1024) if info.get('memory_info') else 0.0
                processes.append(Process(
                    pid=info['pid'],
                    name=info['name'],
                    executable=info['exe'],
                    cpu_percent=info['cpu_percent'] or 0.0,
                    memory_mb=mem_mb
                ))
            except (self.psutil.NoSuchProcess, self.psutil.AccessDenied, self.psutil.ZombieProcess):
                pass
        return processes

    def get_system_info(self) -> SystemInfo:
        os_name = platform.system()
        os_version = platform.version()
        architecture = platform.machine()
        hostname = platform.node()
        
        cpu_cores = 0
        total_memory_mb = 0.0
        
        if self.psutil:
            cpu_cores = self.psutil.cpu_count(logical=True) or 0
            mem = self.psutil.virtual_memory()
            total_memory_mb = mem.total / (1024 * 1024)
            
