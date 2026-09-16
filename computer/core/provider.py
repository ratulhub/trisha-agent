from abc import ABC, abstractmethod
from typing import List, Optional, Set
from .models import Window, Process, Screen, SystemInfo, Application
from .capabilities import Capability
from .exceptions import CapabilityNotSupportedError
from .filesystem import FileSystemProvider

class ComputerProvider(ABC):
    """Abstract base class for platform-specific computer implementations."""
    
    @property
    @abstractmethod
    def capabilities(self) -> Set[Capability]:
        """Returns the set of capabilities supported by this provider."""
        pass
        
    def check_capability(self, capability: Capability):
        if capability not in self.capabilities:
            raise CapabilityNotSupportedError(f"Capability {capability} is not supported by {self.__class__.__name__}")
            
    @property
    @abstractmethod
    def filesystem(self) -> FileSystemProvider:
        """Returns the filesystem provider."""
        pass

    # ==========================================
    # System Info
    # ==========================================
    @abstractmethod
    def get_system_info(self) -> SystemInfo:
        pass
        
