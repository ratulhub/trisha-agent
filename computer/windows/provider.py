from typing import List, Optional, Set
import subprocess
from ..core.provider import ComputerProvider
from ..core.models import Window, Process, Screen, SystemInfo, Application
from ..core.capabilities import Capability
from ..core.exceptions import ProcessLaunchError

from .window_manager import WindowsWindowManager
from .process_manager import WindowsProcessManager
from .ui_automation import WindowsUIAutomation
from .app_discovery import WindowsAppDiscovery
from .filesystem import WindowsFileSystemProvider

class WindowsProvider(ComputerProvider):
    def __init__(self):
        self._window_manager = WindowsWindowManager()
        self._process_manager = WindowsProcessManager()
        self._ui = WindowsUIAutomation()
        self._app_discovery = WindowsAppDiscovery()
        self._filesystem = WindowsFileSystemProvider()
        
        self._capabilities = {
            Capability.SYSTEM_INFO,
            Capability.PROCESS_MANAGEMENT,
            Capability.WINDOW_MANAGEMENT,
            Capability.UI_AUTOMATION,
            Capability.SYSTEM_INFO, # Reusing for system discovery
            Capability.FILESYSTEM,
        }

    @property
    def capabilities(self) -> Set[Capability]:
        return self._capabilities

    @property
    def filesystem(self) -> WindowsFileSystemProvider:
        return self._filesystem

    def get_system_info(self) -> SystemInfo:
        return self._process_manager.get_system_info()

    def get_screens(self) -> List[Screen]:
        return self._window_manager.get_screens()
        
    def list_applications(self) -> List[Application]:
        return self._app_discovery.list_applications()

    def list_windows(self) -> List[Window]:
        return self._window_manager.list_windows()

