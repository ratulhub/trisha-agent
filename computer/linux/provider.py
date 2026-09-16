from typing import List, Optional, Set
import subprocess

from ..core.provider import ComputerProvider
from ..core.models import Window, Process, Screen, SystemInfo, Application
from ..core.capabilities import Capability
from ..core.exceptions import ProcessLaunchError

from .window_manager import LinuxWindowManager
from .process_manager import LinuxProcessManager
from .ui_automation import LinuxUIAutomation
from .app_discovery import LinuxAppDiscovery
from .filesystem import LinuxFileSystemProvider

class LinuxProvider(ComputerProvider):
    def __init__(self):
        self._window_manager = LinuxWindowManager()
        self._process_manager = LinuxProcessManager()
        self._ui = LinuxUIAutomation()
        self._app_discovery = LinuxAppDiscovery()
        self._filesystem = LinuxFileSystemProvider()

        self._capabilities = {
            Capability.SYSTEM_INFO,
            Capability.PROCESS_MANAGEMENT,
            Capability.WINDOW_MANAGEMENT,
            Capability.UI_AUTOMATION,
            Capability.FILESYSTEM,
            Capability.TERMINAL_CONTROL,
        }

    @property
    def capabilities(self) -> Set[Capability]:
        return self._capabilities

    @property
    def filesystem(self) -> LinuxFileSystemProvider:
        return self._filesystem

    def get_system_info(self) -> SystemInfo:
        return self._process_manager.get_system_info()

    def get_screens(self) -> List[Screen]:
        return self._window_manager.get_screens()

    def list_applications(self) -> List[Application]:
        return self._app_discovery.list_applications()

