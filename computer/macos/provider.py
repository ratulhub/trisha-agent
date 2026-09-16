from typing import List, Optional, Set
import subprocess

from ..core.provider import ComputerProvider
from ..core.models import Window, Process, Screen, SystemInfo, Application
from ..core.capabilities import Capability
from ..core.exceptions import ProcessLaunchError

from .window_manager import MacOSWindowManager
from .process_manager import MacOSProcessManager
from .ui_automation import MacOSUIAutomation
from .app_discovery import MacOSAppDiscovery
from .filesystem import MacOSFileSystemProvider

class MacOSProvider(ComputerProvider):
    def __init__(self):
        self._window_manager = MacOSWindowManager()
        self._process_manager = MacOSProcessManager()
        self._ui = MacOSUIAutomation()
        self._app_discovery = MacOSAppDiscovery()
        self._filesystem = MacOSFileSystemProvider()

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
    def filesystem(self) -> MacOSFileSystemProvider:
        return self._filesystem

    def get_system_info(self) -> SystemInfo:
        return self._process_manager.get_system_info()

    def get_screens(self) -> List[Screen]:
        return self._window_manager.get_screens()

    def list_applications(self) -> List[Application]:
        return self._app_discovery.list_applications()

    def list_windows(self) -> List[Window]:
        return self._window_manager.list_windows()

